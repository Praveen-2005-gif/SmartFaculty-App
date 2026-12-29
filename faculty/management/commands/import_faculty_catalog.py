import json
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from faculty.models import Branch, Faculty
from timetable.models import TimetableSlot


class Command(BaseCommand):
    help = 'Import public faculty and timetable data without importing student or login records.'

    def handle(self, *args, **options):
        data_path = Path(__file__).resolve().parents[2] / 'data' / 'faculty_catalog.json'
        try:
            data = json.loads(data_path.read_text(encoding='utf-8'))
        except (OSError, json.JSONDecodeError) as exc:
            raise CommandError(f'Could not read faculty catalog at {data_path}: {exc}') from exc

        required_keys = {'branches', 'faculty', 'timetable'}
        if not required_keys.issubset(data):
            raise CommandError('Faculty catalog must contain branches, faculty, and timetable lists.')

        branches = {}
        faculty = {}
        branch_created = 0
        faculty_created = 0
        slots_created = 0
        slots_updated = 0

        with transaction.atomic():
            for row in data['branches']:
                branch, created = Branch.objects.get_or_create(name=row['name'])
                branches[row['name']] = branch
                branch_created += int(created)

            for row in data['faculty']:
                branch_name = row['branch']
                if branch_name not in branches:
                    raise CommandError(f"Unknown branch '{branch_name}' in faculty catalog.")
                values = {
                    'name': row['name'],
                    'designation': row['designation'],
                    'branch': branches[branch_name],
                    'department': row['department'],
                    'cabin_no': row['cabin_no'],
                    'current_status': row['current_status'],
                }
                item, created = Faculty.objects.update_or_create(
                    faculty_id=row['faculty_id'],
                    defaults=values,
                )
                faculty[row['faculty_id']] = item
                faculty_created += int(created)

            for row in data['timetable']:
                faculty_id = row['faculty_id']
                if faculty_id not in faculty:
                    raise CommandError(f"Unknown faculty ID '{faculty_id}' in timetable catalog.")
                _, created = TimetableSlot.objects.update_or_create(
                    faculty=faculty[faculty_id],
                    day_of_week=row['day_of_week'],
                    time_slot=row['time_slot'],
                    subject_code=row['subject_code'],
                    section=row['section'],
                    defaults={
                        'room_no': row['room_no'],
                        'is_busy': row['is_busy'],
                    },
                )
                slots_created += int(created)
                slots_updated += int(not created)

        self.stdout.write(self.style.SUCCESS(
            f'Faculty catalog imported: {branch_created} branches created, '
            f'{faculty_created} faculty profiles created, {slots_created} timetable rows created, '
            f'{slots_updated} timetable rows updated.'
        ))
