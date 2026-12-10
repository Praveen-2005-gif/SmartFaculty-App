from django.db import models
from faculty.models import Faculty

DAYS_OF_WEEK = [
    (0, 'Monday'),
    (1, 'Tuesday'),
    (2, 'Wednesday'),
    (3, 'Thursday'),
    (4, 'Friday'),
    (5, 'Saturday'),
]

TIME_SLOTS = [
    ('08:45 - 09:40', 'Period 1 (08:45 - 09:40)'),
    ('09:40 - 10:35', 'Period 2 (09:40 - 10:35)'),
    ('10:50 - 11:45', 'Period 3 (10:50 - 11:45)'),
    ('11:45 - 12:40', 'Period 4 (11:45 - 12:40)'),
    ('01:40 - 02:35', 'Period 5 (01:40 - 02:35)'),
    ('02:35 - 03:30', 'Period 6 (02:35 - 03:30)'),
    ('03:30 - 04:25', 'Period 7 (03:30 - 04:25)'),
    ('04:25 - 05:20', 'Period 8 (04:25 - 05:20)'),
]


class TimetableSlot(models.Model):
    faculty = models.ForeignKey(Faculty, on_delete=models.CASCADE, related_name='timetable')
    day_of_week = models.IntegerField(choices=DAYS_OF_WEEK)
    time_slot = models.CharField(max_length=20, choices=TIME_SLOTS)
    subject_code = models.CharField(max_length=40, blank=True)
    section = models.CharField(max_length=30, blank=True)
    room_no = models.CharField(max_length=20, blank=True)
    is_busy = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.faculty.name} | {self.get_day_of_week_display()} | {self.time_slot}"
