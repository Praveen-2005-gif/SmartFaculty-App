from django.db import migrations


def update_midday_period_times(apps, schema_editor):
    TimetableSlot = apps.get_model('timetable', 'TimetableSlot')
    TimetableSlot.objects.filter(time_slot='10:55 - 11:50').update(time_slot='10:50 - 11:45')
    TimetableSlot.objects.filter(time_slot='11:50 - 12:45').update(time_slot='11:45 - 12:40')


class Migration(migrations.Migration):
    dependencies = [('timetable', '0005_allow_overlapping_faculty_slots')]

    operations = [migrations.RunPython(update_midday_period_times, migrations.RunPython.noop)]
