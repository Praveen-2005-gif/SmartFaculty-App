from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.db import IntegrityError, transaction
from django.shortcuts import get_object_or_404, redirect, render
from django.http import HttpResponseRedirect
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import ensure_csrf_cookie
from django.middleware.csrf import rotate_token
from django.views.decorators.cache import never_cache
from django.utils import timezone
import logging

from prediction.predict import get_ml_dashboard_data
from timetable.models import DAYS_OF_WEEK, TIME_SLOTS, TimetableSlot

from .models import Appointment, Branch, Faculty, StudentProfile

logger = logging.getLogger(__name__)


def csrf_failure(request, reason=''):
    """Refresh a stale form token and return users to the form with guidance."""
    rotate_token(request)
    messages.error(request, 'Your form security token expired. The page was refreshed; please submit it again.')
    path = request.path
    if path.startswith('/faculty/'):
        destination = '/faculty/login/' if path.endswith('/login/') else '/faculty/profile/'
    elif path.startswith('/student/'):
        destination = '/student/login/' if path.endswith('/login/') else '/student/'
    else:
        destination = '/login/'
    return HttpResponseRedirect(destination)


def _dashboard_for_user(user):
    if user.is_staff:
        return 'admin_dashboard'
    if Faculty.objects.filter(user=user).exists():
        return 'faculty_dashboard'
    if StudentProfile.objects.filter(user=user).exists():
        return 'student_dashboard'
    return 'login'


def _set_live_faculty_status(faculties, now=None):
    """Add a timetable-based display status while honoring manual overrides."""
    faculties = list(faculties)
    now = now or timezone.localtime()
    faculty_ids = [faculty.id for faculty in faculties]
    scheduled_slots = TimetableSlot.objects.filter(
        faculty_id__in=faculty_ids,
        day_of_week=now.weekday(),
        is_busy=True,
    ).values_list('faculty_id', 'time_slot')

    active_faculty_ids = set()
    slot_order = {value: index for index, (value, _label) in enumerate(TIME_SLOTS)}
    current_time = now.time()
    for faculty_id, slot in scheduled_slots:
        index = slot_order.get(slot)
        if index is None:
            continue
        start_text, end_text = slot.split(' - ', 1)
        start_hour, start_minute = map(int, start_text.split(':'))
        end_hour, end_minute = map(int, end_text.split(':'))
        if index >= 4:  # Periods 5–8 are afternoon times in TIME_SLOTS.
            start_hour += 12
            end_hour += 12
        start = current_time.replace(hour=start_hour, minute=start_minute, second=0, microsecond=0)
        end = current_time.replace(hour=end_hour, minute=end_minute, second=0, microsecond=0)
        if start <= current_time < end:
            active_faculty_ids.add(faculty_id)

    for faculty in faculties:
        if faculty.current_status in {'On Leave', 'Meeting'}:
            faculty.display_status = faculty.current_status
        elif faculty.id in active_faculty_ids:
            faculty.display_status = 'In Class'
        else:
            faculty.display_status = 'Available'
    return faculties


@never_cache
@ensure_csrf_cookie
def portal_home(request):
    # Treat the site root as the fresh-start screen even if this browser has
    # a saved login session from a previous run.
    if request.user.is_authenticated:
        logout(request)
    return render(request, 'portal_home.html')


def _has_role(user, role):
    if role == 'admin':
        return user.is_staff
    if role == 'faculty':
        return Faculty.objects.filter(user=user).exists()
    if role == 'student':
        return StudentProfile.objects.filter(user=user).exists()
    return True


@ensure_csrf_cookie
@never_cache
def login_view(request, role='any'):
    if request.user.is_authenticated:
        destination = _dashboard_for_user(request.user)
        if destination != 'login' and _has_role(request.user, role):
            return redirect(destination)
        if destination == 'login':
            logout(request)
            messages.error(request, 'This account has no assigned role. Contact the administrator.')
        else:
            messages.error(request, 'That account cannot use this portal.')

    if request.method == 'POST':
        username = (request.POST.get('username') or '').strip()
        password = request.POST.get('password') or ''
        if role == 'faculty':
            faculty_match = Faculty.objects.filter(faculty_id__iexact=username).select_related('user').first()
            if faculty_match and faculty_match.user_id:
                username = faculty_match.user.username
        user = authenticate(request, username=username, password=password)
        if user is not None:
            if _has_role(user, role):
                login(request, user)
                return redirect(_dashboard_for_user(user))
            messages.error(request, 'This account is not registered for that portal.')
        else:
            messages.error(request, 'Invalid username or password.')

    return render(request, 'login.html', {'portal_role': role})


def student_login(request):
    return login_view(request, 'student')


def faculty_login(request):
    return login_view(request, 'faculty')


def admin_portal_login(request):
    return login_view(request, 'admin')


@ensure_csrf_cookie
def register_student(request):
    if request.user.is_authenticated:
        return redirect(_dashboard_for_user(request.user))

    if request.method == 'POST':
        first_name = (request.POST.get('first_name') or '').strip()
        last_name = (request.POST.get('last_name') or '').strip()
        usn = (request.POST.get('usn') or '').strip().upper()
        university_seat_number = (request.POST.get('university_seat_number') or '').strip().upper()
        email = (request.POST.get('email') or '').strip().lower()
        photo = request.FILES.get('photo')
        password = request.POST.get('password') or ''
        password_confirm = request.POST.get('password_confirm') or ''

        if not all((first_name, last_name, usn, email, password, password_confirm)):
            messages.error(request, 'Please complete every field.')
        elif len(password) < 8:
            messages.error(request, 'Use a password with at least 8 characters.')
        elif not usn.startswith(('1AY', 'AIT')) or len(usn) < 7 or not usn[-3:].isdigit():
            messages.error(request, 'Enter a valid AUID beginning with 1AY or AIT and ending with 3 digits.')
        elif password != password_confirm:
            messages.error(request, 'The passwords do not match.')
        else:
            username_exists = User.objects.filter(username__iexact=usn).exists()
            profile_exists = StudentProfile.objects.filter(usn__iexact=usn).exists()
            if username_exists or profile_exists:
                logger.warning(
                    'Student registration duplicate: username_exists=%s profile_exists=%s',
                    username_exists,
                    profile_exists,
                )
                messages.error(request, f'An account with AUID {usn} already exists.')
            else:
                try:
                    with transaction.atomic():
                        user = User.objects.create_user(
                            username=usn,
                            password=password,
                            first_name=first_name,
                            last_name=last_name,
                        )
                        StudentProfile.objects.create(
                            user=user,
                            usn=usn,
                            university_seat_number=university_seat_number,
                            email=email,
                            photo=photo,
                        )
                    messages.success(request, 'Your student account has been created. Please sign in.')
                    return redirect('student_login')
                except IntegrityError:
                    logger.exception('Student registration failed because of a database constraint.')
                    username_exists = User.objects.filter(username__iexact=usn).exists()
                    profile_exists = StudentProfile.objects.filter(usn__iexact=usn).exists()
                    if username_exists or profile_exists:
                        messages.error(request, f'An account with AUID {usn} already exists.')
                    else:
                        messages.error(request, 'Registration could not be completed because of a database constraint. Please try again or contact the administrator.')

    return render(request, 'register.html')


@ensure_csrf_cookie
def register_faculty(request):
    if request.user.is_authenticated:
        return redirect(_dashboard_for_user(request.user))

    if request.method == 'POST':
        faculty_id = (request.POST.get('faculty_id') or '').strip()
        registration_code = (request.POST.get('registration_code') or '').strip()
        college_email = (request.POST.get('college_email') or '').strip().lower()
        photo = request.FILES.get('photo')
        password = request.POST.get('password') or ''
        password_confirm = request.POST.get('password_confirm') or ''
        faculty = Faculty.objects.filter(
            faculty_id__iexact=faculty_id,
            registration_code=registration_code,
            user__isnull=True,
        ).first()

        if not all((faculty_id, registration_code, college_email, password, password_confirm)):
            messages.error(request, 'Please complete every field.')
        elif not college_email.endswith('@acharya.ac.in'):
            messages.error(request, 'Use your college email ending in @acharya.ac.in.')
        elif faculty is None:
            messages.error(request, 'Faculty ID or registration code is invalid, or the account is already registered.')
        elif len(password) < 8:
            messages.error(request, 'Use a password with at least 8 characters.')
        elif password != password_confirm:
            messages.error(request, 'The passwords do not match.')
        elif User.objects.filter(username__iexact=faculty_id).exists():
            messages.error(request, 'An account already uses that Faculty ID.')
        else:
            try:
                with transaction.atomic():
                    user = User.objects.create_user(username=faculty_id, email=college_email, password=password, first_name=faculty.name)
                    faculty.user = user
                    faculty.college_email = college_email
                    faculty.photo = photo
                    faculty.registration_code = ''
                    faculty.save(update_fields=['user', 'college_email', 'photo', 'registration_code'])
                login(request, user)
                messages.success(request, 'Your faculty account is ready.')
                return redirect('faculty_dashboard')
            except IntegrityError:
                messages.error(request, 'An account already uses that Faculty ID.')

    return render(request, 'faculty_register.html')


@require_POST
def logout_view(request):
    logout(request)
    return redirect('login')


@login_required(login_url='admin_portal_login')
@user_passes_test(lambda user: user.is_staff, login_url='admin_portal_login')
def admin_dashboard(request):
    if request.method == 'POST' and request.POST.get('action') == 'add_branch':
        branch_name = (request.POST.get('branch_name') or '').strip()
        if not branch_name:
            messages.error(request, 'Enter a branch name.')
        elif Branch.objects.filter(name__iexact=branch_name).exists():
            messages.error(request, 'That branch already exists.')
        else:
            Branch.objects.create(name=branch_name)
            messages.success(request, f'{branch_name} branch added.')
        return redirect('admin_dashboard')

    faculty_records = Faculty.objects.all()
    faculties = _set_live_faculty_status(faculty_records)
    appointments = Appointment.objects.select_related('faculty').order_by('-id')
    context = {
        'total_faculty': len(faculties),
        'available_count': sum(f.display_status == 'Available' for f in faculties),
        'in_class_count': sum(f.display_status == 'In Class' for f in faculties),
        'pending_appointments': appointments.filter(status='Pending').count(),
        'faculties': faculties,
        'branches': Branch.objects.order_by('name'),
        'appointments': appointments,
        'timetable_slots': TimetableSlot.objects.select_related('faculty').order_by('faculty__name', 'day_of_week', 'time_slot')[:30],
    }
    return render(request, 'admin_dashboard.html', context)


@login_required(login_url='faculty_login')
def faculty_dashboard(request):
    faculty = Faculty.objects.filter(user=request.user).first()
    if faculty is None:
        messages.error(request, 'This account is not linked to a faculty profile. Contact the administrator.')
        logout(request)
        return redirect('login')

    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'update_status':
            status_val = request.POST.get('status')
            valid_statuses = {choice[0] for choice in Faculty.STATUS_CHOICES}
            if status_val in valid_statuses:
                faculty.current_status = status_val
                faculty.save()
                messages.success(request, f'Status updated to {faculty.current_status}.')
        elif action == 'appointment_action':
            appt_id = request.POST.get('appt_id')
            decision = request.POST.get('decision')
            if appt_id and decision in {'Approved', 'Rejected', 'Completed'}:
                appointment = get_object_or_404(Appointment, id=appt_id, faculty=faculty)
                if decision == 'Completed' and appointment.status != 'Approved':
                    messages.error(request, 'Only approved appointments can be marked complete.')
                elif decision in {'Approved', 'Rejected'} and appointment.status not in {'Pending', 'Rejected'}:
                    messages.error(request, 'Only pending or rejected requests can be reviewed.')
                else:
                    previous_status = appointment.status
                    appointment.status = decision
                    appointment.save(update_fields=['status'])
                    if decision == 'Completed':
                        messages.success(request, 'Meeting marked complete and removed from both dashboards.')
                    elif decision == 'Approved' and previous_status == 'Rejected':
                        messages.success(request, 'Rejected appointment approved again.')
                    else:
                        messages.success(request, f'Appointment marked {appointment.status}.')
        elif action in {'save_timetable_slot', 'delete_timetable_slot'}:
            slot_id = request.POST.get('slot_id')
            slot = None
            if slot_id:
                slot = get_object_or_404(TimetableSlot, id=slot_id, faculty=faculty)

            if action == 'delete_timetable_slot':
                if slot is None:
                    messages.error(request, 'Choose a timetable entry to remove.')
                else:
                    slot.delete()
                    messages.success(request, 'Timetable entry removed.')
                return redirect('faculty_dashboard')

            day = request.POST.get('day_of_week')
            time_slot = request.POST.get('time_slot')
            subject_code = (request.POST.get('subject_code') or '').strip()
            section = (request.POST.get('section') or '').strip()
            room_no = (request.POST.get('room_no') or '').strip()
            valid_days = {str(value) for value, _label in TimetableSlot._meta.get_field('day_of_week').choices}
            valid_times = {value for value, _label in TIME_SLOTS}
            if day not in valid_days or time_slot not in valid_times:
                messages.error(request, 'Choose a valid day and time period.')
            elif TimetableSlot.objects.filter(
                faculty=faculty, day_of_week=day, time_slot=time_slot,
            ).exclude(pk=slot.pk if slot else None).exists():
                messages.error(request, 'You already have a timetable entry for that day and period.')
            else:
                if slot is None:
                    slot = TimetableSlot(faculty=faculty)
                slot.day_of_week = int(day)
                slot.time_slot = time_slot
                slot.subject_code = subject_code
                slot.section = section
                slot.room_no = room_no
                slot.is_busy = True
                slot.save()
                recipient = faculty.college_email or request.user.email
                if recipient:
                    try:
                        send_mail(
                            subject='Your faculty timetable was updated',
                            message=(
                                f"Hello {faculty.name},\n\nYour timetable entry was "
                                f"{'updated' if slot_id else 'added'}:\n"
                                f"{slot.get_day_of_week_display()}, {slot.time_slot}\n"
                                f"Subject: {slot.subject_code or 'Class'}\n"
                                f"Section: {slot.section or 'Not specified'}\n"
                                f"Room: {slot.room_no or 'Not specified'}\n\n"
                                'Sign in to FacultySync AI to view your timetable.'
                            ),
                            from_email=None,
                            recipient_list=[recipient],
                            fail_silently=False,
                        )
                        messages.success(request, f'Timetable saved. A notification was sent to {recipient}.')
                    except Exception:
                        messages.warning(request, 'Timetable saved, but the email notification could not be sent.')
                else:
                    messages.warning(request, 'Timetable saved, but no faculty email address is on file.')
        return redirect('faculty_dashboard')

    period_order = {slot[0]: index for index, slot in enumerate(TIME_SLOTS)}
    faculty = _set_live_faculty_status([faculty])[0]
    slots = list(TimetableSlot.objects.filter(faculty=faculty))
    slots.sort(key=lambda slot: (slot.day_of_week, period_order.get(slot.time_slot, len(period_order))))
    day_names = ('Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday')
    timetable_rows = []
    for day_index, day_name in enumerate(day_names):
        cells = []
        for time_value, time_label in TIME_SLOTS:
            matching = [slot for slot in slots if slot.day_of_week == day_index and slot.time_slot == time_value]
            cells.append({
                'time': time_value,
                'classes': matching,
            })
        timetable_rows.append({'day': day_name, 'cells': cells})
    appointments = Appointment.objects.filter(faculty=faculty).exclude(status='Completed').order_by('-id')
    return render(request, 'faculty_dashboard.html', {
        'faculty': faculty,
        'slots': slots,
        'timetable_rows': timetable_rows,
        'time_periods': TIME_SLOTS,
        'days_of_week': DAYS_OF_WEEK,
        'appointments': appointments,
        'pending_appointment_count': appointments.filter(status='Pending').count(),
    })


@login_required(login_url='faculty_login')
@ensure_csrf_cookie
def faculty_profile(request):
    faculty = get_object_or_404(Faculty, user=request.user)
    if request.method == 'POST':
        email = (request.POST.get('college_email') or '').strip().lower()
        phone_number = (request.POST.get('phone_number') or '').strip()
        photo = request.FILES.get('photo')
        if not email.endswith('@acharya.ac.in'):
            messages.error(request, 'Enter your college email ending in @acharya.ac.in.')
        else:
            faculty.college_email = email
            faculty.phone_number = phone_number
            if photo:
                faculty.photo = photo
            faculty.save(update_fields=['college_email', 'phone_number', 'photo'])
            request.user.email = email
            request.user.save(update_fields=['email'])
            messages.success(request, 'Your faculty profile has been updated.')
            return redirect('faculty_profile')
    return render(request, 'faculty_profile.html', {'faculty': faculty})


@login_required(login_url='student_login')
def student_dashboard(request):
    profile = StudentProfile.objects.filter(user=request.user).first()
    if profile is None:
        messages.error(request, 'Student dashboard is available only to student accounts.')
        return redirect(_dashboard_for_user(request.user))

    faculties = _set_live_faculty_status(Faculty.objects.all())

    if request.method == 'POST':
        faculty_id = request.POST.get('faculty_id')
        date_val = request.POST.get('date')
        time_slot = request.POST.get('time_slot')
        purpose = (request.POST.get('purpose') or '').strip()

        if not faculty_id or not date_val or not time_slot or not purpose:
            messages.error(request, 'Please fill out all appointment fields.')
            return redirect('student_dashboard')

        faculty = get_object_or_404(Faculty, id=faculty_id)
        if Appointment.objects.filter(faculty=faculty, date=date_val, time_slot=time_slot, status='Approved').exists():
            messages.error(request, 'Slot already booked for this faculty!')
        else:
            Appointment.objects.create(
                student_name=request.user.get_full_name(),
                student_usn=profile.usn,
                faculty=faculty,
                date=date_val,
                time_slot=time_slot,
                purpose=purpose,
            )
            messages.success(request, f'Your request was sent to {faculty.name} and is waiting for their response.')
        return redirect('student_dashboard')

    raw_faculty_id = request.GET.get('faculty_id')
    try:
        selected_faculty_id = int(raw_faculty_id) if raw_faculty_id else None
    except (TypeError, ValueError):
        selected_faculty_id = None

    raw_day = request.GET.get('day')
    try:
        selected_day = int(raw_day) if raw_day is not None else 0
        if selected_day not in range(5):
            selected_day = 0
    except (TypeError, ValueError):
        selected_day = 0

    try:
        ml_data = get_ml_dashboard_data(selected_faculty_id, selected_day)
    except Exception:
        logger.exception('ML availability prediction failed for faculty id %s.', selected_faculty_id)
        ml_data = get_ml_dashboard_data(None, selected_day)

    return render(request, 'student_dashboard.html', {
        'faculties': faculties,
        'time_slots': [slot[0] for slot in TIME_SLOTS],
        'appointments': Appointment.objects.select_related('faculty').filter(
            student_usn=profile.usn,
        ).exclude(status='Completed').order_by('-id')[:10],
        'ml_data': ml_data,
        'selected_faculty_id': selected_faculty_id,
        'selected_day': selected_day,
        'student_profile': profile,
    })
