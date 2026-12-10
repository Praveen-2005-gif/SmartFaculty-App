from django.contrib import admin
from .models import TimetableSlot


@admin.register(TimetableSlot)
class TimetableSlotAdmin(admin.ModelAdmin):
    list_display = ('faculty', 'day_of_week', 'time_slot', 'subject_code', 'section', 'room_no', 'is_busy')
    list_filter = ('day_of_week', 'is_busy')
