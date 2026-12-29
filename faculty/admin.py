from django.contrib import admin
from django.contrib import messages
from django import forms
from .accounts import ensure_faculty_account
from .models import Appointment, Branch, Faculty, StudentProfile


@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    search_fields = ('name',)


class StudentProfileAdminForm(forms.ModelForm):
    class Meta:
        model = StudentProfile
        fields = '__all__'
        labels = {
            'usn': 'AUID',
            'university_seat_number': 'University seat number (USN)',
        }


@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    form = StudentProfileAdminForm
    list_display = ('auid', 'user')
    search_fields = ('usn', 'user__first_name', 'user__last_name', 'user__username')

    @admin.display(description='AUID')
    def auid(self, obj):
        return obj.usn


@admin.register(Faculty)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ('faculty_id', 'name', 'designation', 'branch', 'department', 'cabin_no', 'current_status', 'user', 'registration_code')
    list_filter = ('branch', 'department', 'current_status')
    search_fields = ('faculty_id', 'name', 'branch__name', 'cabin_no')

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        user, created = ensure_faculty_account(obj)
        if created:
            self.message_user(
                request,
                f"Faculty login created. Username: {obj.faculty_id}; initial password: acharya12345. Share these credentials privately.",
                messages.SUCCESS,
            )


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('student_usn', 'student_name', 'faculty', 'date', 'time_slot', 'status')
    list_filter = ('status', 'date')
    search_fields = ('student_usn', 'student_name')
