from django.http import JsonResponse
from .models import TimetableSlot


def faculty_schedule_api(request, faculty_id):
    slots = list(TimetableSlot.objects.filter(faculty_id=faculty_id).values(
        'day_of_week', 'time_slot', 'subject_code', 'section', 'room_no', 'is_busy'
    ))
    return JsonResponse({'slots': slots})
