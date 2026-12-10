from django.db import models
from django.contrib.auth.models import User
import secrets


class StudentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile')
    usn = models.CharField(max_length=20, unique=True)
    university_seat_number = models.CharField(max_length=30, blank=True, default='')
    email = models.EmailField(blank=True)
    photo = models.FileField(upload_to='profile_photos/students/', blank=True, null=True)

    def __str__(self):
        return f"{self.user.get_full_name()} ({self.usn})"


class Branch(models.Model):
    name = models.CharField(max_length=80, unique=True)

    def __str__(self):
        return self.name


class Faculty(models.Model):
    STATUS_CHOICES = [
        ('Available', 'Available in Cabin'),
        ('In Class', 'In Lecture / Lab'),
        ('Meeting', 'Department Meeting'),
        ('On Leave', 'On Leave'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    faculty_id = models.CharField(max_length=20, unique=True)
    college_email = models.EmailField(blank=True, default='')
    phone_number = models.CharField(max_length=20, blank=True, default='')
    photo = models.FileField(upload_to='profile_photos/faculty/', blank=True, null=True)
    name = models.CharField(max_length=100)
    designation = models.CharField(max_length=100, blank=True, default='Assistant Professor')
    branch = models.ForeignKey(Branch, on_delete=models.PROTECT, related_name='faculties')
    department = models.CharField(max_length=50, default='CSE / AIML')
    cabin_no = models.CharField(max_length=20)
    registration_code = models.CharField(max_length=32, blank=True, default='')
    current_status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Available')
    updated_at = models.DateTimeField(auto_now=True)

    def create_registration_code(self):
        self.registration_code = secrets.token_urlsafe(8)
        self.save(update_fields=['registration_code'])

    def __str__(self):
        return f"{self.name} ({self.cabin_no})"


class Appointment(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Rejected', 'Rejected'),
        ('Completed', 'Completed'),
    ]
    student_name = models.CharField(max_length=100)
    student_usn = models.CharField(max_length=20)  
    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE, related_name='appointments')
    date = models.DateField()
    time_slot = models.CharField(max_length=30)
    purpose = models.TextField()
    status = models.CharField(max_length=15, choices=STATUS_CHOICES, default='Pending')

    def __str__(self):
        return f"{self.student_usn} -> {self.faculty.name} ({self.time_slot})"
