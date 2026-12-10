from django.contrib.auth.models import User
from django.db import transaction

from .models import Faculty


DEFAULT_INITIAL_PASSWORD = 'acharya12345'


@transaction.atomic
def ensure_faculty_account(faculty):
    """Give a faculty profile an ID-based login without resetting existing passwords."""
    user = faculty.user
    if user is not None:
        if user.username != faculty.faculty_id:
            conflict = User.objects.filter(username__iexact=faculty.faculty_id).exclude(pk=user.pk).exists()
            if conflict:
                raise ValueError(f"A different account already uses faculty ID {faculty.faculty_id} as its username.")
            user.username = faculty.faculty_id
            user.save(update_fields=['username'])
        return user, False

    user = User.objects.filter(username__iexact=faculty.faculty_id).first()
    if user is not None:
        linked_to_another_faculty = Faculty.objects.filter(user=user).exclude(pk=faculty.pk).exists()
        if linked_to_another_faculty or hasattr(user, 'student_profile') or user.is_staff:
            raise ValueError(f"Username {faculty.faculty_id} is already assigned to another account.")
        created = False
    else:
        user = User.objects.create_user(
            username=faculty.faculty_id,
            password=DEFAULT_INITIAL_PASSWORD,
            first_name=faculty.name,
        )
        created = True

    faculty.user = user
    faculty.registration_code = ''
    faculty.save(update_fields=['user', 'registration_code'])
    return user, created


def ensure_default_admin_account():
    """Create the default admin login on a fresh database; preserve existing passwords."""
    user = User.objects.filter(username__iexact='admin').first()
    if user is None:
        user = User.objects.create_superuser(
            username='admin',
            email='',
            password=DEFAULT_INITIAL_PASSWORD,
        )
        return user, True

    changed_fields = []
    if not user.is_staff:
        user.is_staff = True
        changed_fields.append('is_staff')
    if not user.is_superuser:
        user.is_superuser = True
        changed_fields.append('is_superuser')
    if not user.is_active:
        user.is_active = True
        changed_fields.append('is_active')
    if changed_fields:
        user.save(update_fields=changed_fields)
    return user, False
