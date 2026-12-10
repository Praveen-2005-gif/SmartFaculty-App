import os
import re
import django
from django.core.management import call_command

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

# Create any missing migration files and database tables before inserting data.
# This makes the script usable on a fresh local development database.
call_command('makemigrations', 'faculty', 'timetable', interactive=False)
call_command('migrate', interactive=False)

from faculty.accounts import ensure_default_admin_account, ensure_faculty_account
from faculty.models import Branch, Faculty
from timetable.models import TimetableSlot

# Remove legacy demo faculty created by earlier versions of this seed script.
Faculty.objects.filter(faculty_id__in=['FAC01', 'FAC02', 'FAC03']).delete()

# Mr. Abhijith S's timetable from the supplied faculty schedule.
abhijith_branch, _ = Branch.objects.get_or_create(name='AI & ML')
abhijith, _ = Faculty.objects.update_or_create(
    faculty_id='AI01204',
    defaults={
        'name': 'Mr. Abhijith S',
        'branch': abhijith_branch,
        'department': 'AI & ML',
        'cabin_no': '',  # Not provided in the source timetable.
    },
)

abhijith_slots = [
    (0, '09:40 - 10:35', 'Machine Learning-II', 'AI09 1F26-LH'),
    (1, '08:45 - 09:40', 'Machine Learning-II', 'AI09 1F26-LH'),
    (2, '11:45 - 12:40', 'Machine Learning-II', 'AI09 1F26-LH'),
    (3, '09:40 - 10:35', 'ML-II Lab (B2)', 'AI09 1F26-LH'),
    (3, '10:50 - 11:45', 'ML-II Lab (B2)', 'AI09 1F26-LH'),
    (4, '09:40 - 10:35', 'ML-II Lab (B1)', 'AI09 1F26-LH'),
    (4, '10:50 - 11:45', 'ML-II Lab (B1)', 'AI09 1F26-LH'),
]
for day, slot, subject, room in abhijith_slots:
    TimetableSlot.objects.update_or_create(
        faculty=abhijith,
        day_of_week=day,
        time_slot=slot,
        defaults={'subject_code': subject, 'room_no': room, 'is_busy': True},
    )

# Ms. Bhumika Rai's timetable from the supplied faculty schedule.
bhumika_branch, _ = Branch.objects.get_or_create(name='AI & ML')
bhumika, _ = Faculty.objects.update_or_create(
    faculty_id='AI01597',
    defaults={
        'name': 'Ms. Bhumika Rai',
        'branch': bhumika_branch,
        'department': 'AI & ML, CSE (Data Science)',
        'cabin_no': '',  # Not provided in the source timetable.
    },
)

bhumika_slots = [
    # Monday: DDCO sections 3B (AI & ML), 3A (CSE Data Science), and 3A (AI & ML).
    (0, '08:45 - 09:40', 'DDCO 3B AI & ML', 'AI09 3F03-LH'),
    (0, '09:40 - 10:35', 'DDCO 3B AI & ML', 'AI09 3F03-LH'),
    (0, '10:50 - 11:45', 'DDCO 3A CSE DS', 'AI09 3F08-LH'),
    (0, '11:45 - 12:40', 'DDCO 3A CSE DS', 'AI09 3F08-LH'),
    (0, '01:40 - 02:35', 'DDCO 3A AI & ML', 'AI09 3F01-LH'),
    (0, '02:35 - 03:30', 'DDCO 3A AI & ML', 'AI09 3F01-LH'),
    # Tuesday repeats the three two-period DDCO classes.
    (1, '08:45 - 09:40', 'DDCO 3B AI & ML', 'AI09 3F03-LH'),
    (1, '09:40 - 10:35', 'DDCO 3B AI & ML', 'AI09 3F03-LH'),
    (1, '10:50 - 11:45', 'DDCO 3A CSE DS', 'AI09 3F08-LH'),
    (1, '11:45 - 12:40', 'DDCO 3A CSE DS', 'AI09 3F08-LH'),
    (1, '01:40 - 02:35', 'DDCO 3A AI & ML', 'AI09 3F01-LH'),
    (1, '02:35 - 03:30', 'DDCO 3A AI & ML', 'AI09 3F01-LH'),
    # The image shows overlapping SH entries; combine the shared period in one slot.
    (1, '03:30 - 04:25', 'DDCO SH 3A DS+AI', 'AI09 3F08/01-LH'),
    (1, '04:25 - 05:20', 'DDCO SH 3B AI & ML', 'AI09 3F03-LH'),
]
for day, slot, subject, room in bhumika_slots:
    TimetableSlot.objects.update_or_create(
        faculty=bhumika,
        day_of_week=day,
        time_slot=slot,
        defaults={'subject_code': subject, 'room_no': room, 'is_busy': True},
    )

# Dr. Harsh Vardhan Harsh's timetable from the supplied faculty schedule.
harsh_branch, _ = Branch.objects.get_or_create(name='AI & ML')
harsh, _ = Faculty.objects.update_or_create(
    faculty_id='AI01564',
    defaults={
        'name': 'Dr. Harsh Vardhan Harsh',
        'branch': harsh_branch,
        'department': 'AI & ML',
        'cabin_no': '',  # Not provided in the source timetable.
    },
)

harsh_slots = [
    (2, '02:35 - 03:30', 'RMIPR (online)', 'AI09 2F13-LH'),
    (2, '03:30 - 04:25', 'RMIPR (online)', 'AI09 2F13-LH'),
    (3, '08:45 - 09:40', 'Research Method IPR', 'AI09 2F13-LH'),
]
for day, slot, subject, room in harsh_slots:
    TimetableSlot.objects.update_or_create(
        faculty=harsh,
        day_of_week=day,
        time_slot=slot,
        defaults={'subject_code': subject, 'room_no': room, 'is_busy': True},
    )

# Mr. Jivin Deglus's timetable from the supplied faculty schedule.
jovin_branch, _ = Branch.objects.get_or_create(name='AI & ML')
jovin, _ = Faculty.objects.update_or_create(
    faculty_id='AI00425',
    defaults={
        'name': 'Mr. Jovin Deglus',
        'branch': jovin_branch,
        'department': 'AI & ML, CSE (Data Science)',
        'cabin_no': '',  # Not provided in the source timetable.
    },
)

jovin_slots = [
    # Monday
    (0, '08:45 - 09:40', 'Data Sec Privacy 7B', 'AI09 1F26-LH'),
    (0, '09:40 - 10:35', 'Data Sec Privacy 7A', 'AI09 1F25-LH'),
    (0, '01:40 - 02:35', 'Crypto & Network Sec', 'AI09 2F08-LH'),
    (0, '02:35 - 03:30', 'Crypto & Network Sec', 'AI09 2F08-LH'),
    # Tuesday
    (1, '08:45 - 09:40', 'Crypto & Network Sec', 'AI09 2F08-LH'),
    (1, '09:40 - 10:35', 'Crypto & Network Sec', 'AI09 2F08-LH'),
    (1, '10:50 - 11:45', 'Data Sec Privacy 7B', 'AI09 1F26-LH'),
    (1, '11:45 - 12:40', 'Data Sec Privacy 7A', 'AI09 1F25-LH'),
    # Wednesday
    (2, '08:45 - 09:40', 'Data Sec Privacy 7B', 'AI09 1F26-LH'),
    (2, '09:40 - 10:35', 'Data Sec Privacy 7A', 'AI09 1F25-LH'),
    (2, '01:40 - 02:35', 'Major Project-II 7A', 'AI09 1F26-LH'),
    (2, '02:35 - 03:30', 'Major Project-II 7A', 'AI09 1F26-LH'),
    (2, '03:30 - 04:25', 'Community Project 3A', 'AI09 3F01-LH'),
    (2, '04:25 - 05:20', 'Mini Project 5A', 'AI09 2F12-LH'),
    # Thursday: the afternoon cells contain overlapping classes in the source.
    (3, '10:50 - 11:45', 'Crypto & Network Sec', 'AI09 2F08-LH'),
    (3, '11:45 - 12:40', 'Crypto & Network Sec', 'AI09 2F08-LH'),
    (3, '01:40 - 02:35', 'Data Sec Privacy 7B', 'AI09 1F26-LH'),
    (3, '02:35 - 03:30', 'Data Sec Privacy 7A', 'AI09 1F25-LH'),
    (3, '03:30 - 04:25', 'Community Project 3B', 'AI09 3F03-LH'),
    (3, '04:25 - 05:20', 'Mini Project 5B', 'AI09 2F13-LH'),
    # Friday labs
    (4, '08:45 - 09:40', 'Data Viz Lab 5A', 'AI09 2F12-LH'),
    (4, '09:40 - 10:35', 'Data Viz Lab 5A', 'AI09 2F12-LH'),
    (4, '01:40 - 02:35', 'Data Viz Lab 5B', 'AI09 2F12-LH'),
    (4, '02:35 - 03:30', 'Data Viz Lab 5B', 'AI09 2F12-LH'),
]
for day, slot, subject, room in jovin_slots:
    TimetableSlot.objects.update_or_create(
        faculty=jovin,
        day_of_week=day,
        time_slot=slot,
        defaults={'subject_code': subject, 'room_no': room, 'is_busy': True},
    )

# Dr. Kavitha Nair R's timetable from the supplied faculty schedule.
kavitha_nair_branch, _ = Branch.objects.get_or_create(name='AI & ML')
kavitha_nair, _ = Faculty.objects.update_or_create(
    faculty_id='AI00378',
    defaults={
        'name': 'Dr. Kavitha Nair R',
        'branch': kavitha_nair_branch,
        'department': 'AI & ML, CSE (Data Science)',
        'cabin_no': '',  # Not provided in the source timetable.
    },
)

kavitha_nair_slots = [
    # Monday
    (0, '08:45 - 09:40', 'SML Lab B1 7A', 'AI09 2F08-LH'),
    (0, '09:40 - 10:35', 'SML Lab B1 7A', 'AI09 2F08-LH'),
    (0, '11:45 - 12:40', 'Stat ML Data Science', 'AI09 2F08-LH'),
    (0, '01:40 - 02:35', 'EDA Lab 3B', 'AI09 3F03-LH'),
    (0, '02:35 - 03:30', 'EDA Lab 3B', 'AI09 3F03-LH'),
    # Tuesday
    (1, '08:45 - 09:40', 'DLRL Lab B1 7A', 'AI09 1F25-LH'),
    (1, '09:40 - 10:35', 'DLRL Lab B1 7A', 'AI09 1F25-LH'),
    (1, '11:45 - 12:40', 'Stat ML Data Science', 'AI09 2F08-LH'),
    # Wednesday
    (2, '08:45 - 09:40', 'SML Lab B2 7A', 'AI09 2F08-LH'),
    (2, '09:40 - 10:35', 'SML Lab B2 7A', 'AI09 2F08-LH'),
    (2, '01:40 - 02:35', 'Major Project-II 7A', 'AI09 2F08-LH'),
    (2, '02:35 - 03:30', 'Major Project-II 7A', 'AI09 2F08-LH'),
    (2, '03:30 - 04:25', 'Community Project 3A', 'AI09 3F08-LH'),
    (2, '04:25 - 05:20', 'Mini Project 5A', 'AI09 2F14-LH'),
    # Thursday
    (3, '08:45 - 09:40', 'DLRL Lab B2 7A', 'AI09 1F25-LH'),
    (3, '09:40 - 10:35', 'DLRL Lab B2 7A', 'AI09 1F25-LH'),
    (3, '01:40 - 02:35', 'EDA Lab 3A', 'AI09 3F01-LH'),
    (3, '02:35 - 03:30', 'EDA Lab 3A', 'AI09 3F01-LH'),
    # Friday
    (4, '11:45 - 12:40', 'Stat ML Data Science', 'AI09 2F08-LH'),
]
for day, slot, subject, room in kavitha_nair_slots:
    TimetableSlot.objects.update_or_create(
        faculty=kavitha_nair,
        day_of_week=day,
        time_slot=slot,
        defaults={'subject_code': subject, 'room_no': room, 'is_busy': True},
    )

# Dr. Melvin Varghese's timetable from the supplied faculty schedule.
melvin_branch, _ = Branch.objects.get_or_create(name='AI & ML')
melvin, _ = Faculty.objects.update_or_create(
    faculty_id='AI01336',
    defaults={
        'name': 'Dr. Melvin Varghese',
        'branch': melvin_branch,
        'department': 'AI & ML',
        'cabin_no': '',  # Not provided in the source timetable.
    },
)

melvin_slots = [
    (0, '09:40 - 10:35', 'Research Method IPR', 'AI09 2F12-LH'),
    (2, '01:40 - 02:35', 'RMIPR (online)', 'AI09 2F12-LH'),
    (2, '02:35 - 03:30', 'RMIPR (online)', 'AI09 2F12-LH'),
]
for day, slot, subject, room in melvin_slots:
    TimetableSlot.objects.update_or_create(
        faculty=melvin,
        day_of_week=day,
        time_slot=slot,
        defaults={'subject_code': subject, 'room_no': room, 'is_busy': True},
    )

# Dr. Mohammad Tahir Miraj's timetable from the supplied faculty schedule.
tahir_branch, _ = Branch.objects.get_or_create(name='AI & ML')
tahir, _ = Faculty.objects.update_or_create(
    faculty_id='AI00825',
    defaults={
        'name': 'Dr. Mohammad Tahir Miraj',
        'branch': tahir_branch,
        'department': 'AI & ML, CSE (Data Science)',
        'cabin_no': '',  # Not provided in the source timetable.
    },
)

tahir_slots = [
    # Monday
    (0, '10:50 - 11:45', 'Open Elective 7A', 'AI09 2F08-LH'),
    (0, '01:40 - 02:35', 'DSA Lab 3A CSE DS', 'AI09 3F08-LH'),
    (0, '02:35 - 03:30', 'DSA Lab 3A CSE DS', 'AI09 3F08-LH'),
    # Tuesday
    (1, '08:45 - 09:40', 'DSA Lab 3A AI ML', 'AI09 3F01-LH'),
    (1, '09:40 - 10:35', 'DSA Lab 3A AI ML', 'AI09 3F01-LH'),
    (1, '10:50 - 11:45', 'Open Elective 7A', 'AI09 2F08-LH'),
    (1, '01:40 - 02:35', 'DSA 3A CSE DS', 'AI09 3F08-LH'),
    (1, '02:35 - 03:30', 'DSA 3A CSE DS', 'AI09 3F08-LH'),
    # Wednesday
    (2, '08:45 - 09:40', 'DSA 3B AI ML', 'AI09 3F03-LH'),
    (2, '09:40 - 10:35', 'NoSQL Databases 5A', 'AI09 2F14-LH'),
    (2, '10:50 - 11:45', 'Open Elective 7A', 'AI09 2F08-LH'),
    (2, '01:40 - 02:35', 'Major Project-II 7A', 'AI09 2F08-LH'),
    (2, '02:35 - 03:30', 'Major Project-II 7A', 'AI09 2F08-LH'),
    (2, '03:30 - 04:25', 'Community Project 3A', 'AI09 3F08-LH'),
    (2, '04:25 - 05:20', 'Mini Project 5A', 'AI09 2F14-LH'),
    # Thursday
    (3, '08:45 - 09:40', 'DSA 3B AI ML', 'AI09 3F03-LH'),
    (3, '09:40 - 10:35', 'DSA 3B AI ML', 'AI09 3F03-LH'),
    (3, '10:50 - 11:45', 'DSA 3A CSE DS', 'AI09 3F08-LH'),
    (3, '01:40 - 02:35', 'NoSQL Databases 5A', 'AI09 2F14-LH'),
    (3, '02:35 - 03:30', 'NoSQL Databases 5A', 'AI09 2F14-LH'),
    # Friday
    (4, '10:50 - 11:45', 'DSA Lab 3B AI ML', 'AI09 3F03-LH'),
    (4, '11:45 - 12:40', 'DSA Lab 3B AI ML', 'AI09 3F03-LH'),
    (4, '01:40 - 02:35', 'DSA SH 3A CSE DS', 'AI09 3F08-LH'),
    # Saturday: the two SH sections overlap in the source timetable.
    (5, '10:50 - 11:45', 'DSA SH 3A DS+3B AI', 'AI09 3F08/03-LH'),
    (5, '11:45 - 12:40', 'DSA SH 3A DS+3B AI', 'AI09 3F08/03-LH'),
]
for day, slot, subject, room in tahir_slots:
    TimetableSlot.objects.update_or_create(
        faculty=tahir,
        day_of_week=day,
        time_slot=slot,
        defaults={'subject_code': subject, 'room_no': room, 'is_busy': True},
    )

# Dr. Mohammed Najbul Hoque's timetable from the supplied faculty schedule.
najbul_branch, _ = Branch.objects.get_or_create(name='CSE (Data Science)')
najbul, _ = Faculty.objects.update_or_create(
    faculty_id='AI01370',
    defaults={
        'name': 'Dr. Mohammed Najbul Hoque',
        'branch': najbul_branch,
        'department': 'CSE (Data Science)',
        'cabin_no': '',  # Not provided in the source timetable.
    },
)

najbul_slots = [
    (2, '02:35 - 03:30', 'RMIPR (offline)', 'AI09 2F14-LH'),
    (2, '03:30 - 04:25', 'RMIPR (online)', 'AI09 2F14-LH'),
    (3, '04:25 - 05:20', 'RMIPR (online)', 'AI09 2F14-LH'),
]
for day, slot, subject, room in najbul_slots:
    TimetableSlot.objects.update_or_create(
        faculty=najbul,
        day_of_week=day,
        time_slot=slot,
        defaults={'subject_code': subject, 'room_no': room, 'is_busy': True},
    )

# Dr. Syed Musab Illahi's timetable from the supplied faculty schedule.
musab_branch, _ = Branch.objects.get_or_create(name='AI & ML')
musab, _ = Faculty.objects.update_or_create(
    faculty_id='AI00604',
    defaults={
        'name': 'Dr. Syed Musab Illahi',
        'branch': musab_branch,
        'department': 'AI & ML, CSE (Data Science)',
        'cabin_no': '',  # Not provided in the source timetable.
    },
)

musab_slots = [
    # Monday
    (0, '08:45 - 09:40', 'Machine Learning-II', 'AI09 1F25-LH'),
    # Tuesday
    (1, '08:45 - 09:40', 'ML-II Lab B2 7A', 'AI09 1F25-LH'),
    (1, '09:40 - 10:35', 'ML-II Lab B2 7A', 'AI09 1F25-LH'),
    (1, '01:40 - 02:35', 'CV Elective 5A', 'AI09 2F12-LH'),
    (1, '02:35 - 03:30', 'CV Elective 5B', 'AI09 2F13-LH'),
    (1, '03:30 - 04:25', 'Data Viz Lab 5A', 'AI09 2F14-LH'),
    (1, '04:25 - 05:20', 'Data Viz Lab 5A', 'AI09 2F14-LH'),
    # Wednesday
    (2, '11:45 - 12:40', 'Machine Learning-II', 'AI09 1F25-LH'),
    # Thursday: both Computer Vision sections overlap in these slots.
    (3, '08:45 - 09:40', 'ML-II Lab B1 7A', 'AI09 1F25-LH'),
    (3, '09:40 - 10:35', 'ML-II Lab B1 7A', 'AI09 1F25-LH'),
    (3, '01:40 - 02:35', 'CV Elective 5A+5B', 'AI09 2F12/13-LH'),
    (3, '02:35 - 03:30', 'CV Elective 5A+5B', 'AI09 2F12/13-LH'),
    # Friday
    (4, '10:50 - 11:45', 'Machine Learning-II', 'AI09 1F25-LH'),
]
for day, slot, subject, room in musab_slots:
    TimetableSlot.objects.update_or_create(
        faculty=musab,
        day_of_week=day,
        time_slot=slot,
        defaults={'subject_code': subject, 'room_no': room, 'is_busy': True},
    )

# Dr. Vijay Shekar S S's timetable from the supplied faculty schedule.
vijay_branch, _ = Branch.objects.get_or_create(name='AI & ML')
vijay, _ = Faculty.objects.update_or_create(
    faculty_id='AI00355',
    defaults={
        'name': 'Dr. Vijay Shekar S S',
        'branch': vijay_branch,
        'department': 'AI & ML',
        'cabin_no': '',  # Not provided in the source timetable.
    },
)

vijay_slots = [
    (0, '11:45 - 12:40', 'Deep Learning RL 7A', 'AI09 1F25-LH'),
    (1, '01:40 - 02:35', 'Deep Learning RL 7B', 'AI09 1F26-LH'),
    (2, '09:40 - 10:35', 'Deep Learning RL 7B', 'AI09 1F26-LH'),
    (3, '10:50 - 11:45', 'Deep Learning RL 7B', 'AI09 1F26-LH'),
    (3, '01:40 - 02:35', 'Deep Learning RL 7A', 'AI09 1F25-LH'),
    (4, '09:40 - 10:35', 'Deep Learning RL 7A', 'AI09 1F25-LH'),
]
for day, slot, subject, room in vijay_slots:
    TimetableSlot.objects.update_or_create(
        faculty=vijay,
        day_of_week=day,
        time_slot=slot,
        defaults={'subject_code': subject, 'room_no': room, 'is_busy': True},
    )

# Dr. Vinod Krishna M Savadi's timetable from the supplied faculty schedule.
vinod_branch, _ = Branch.objects.get_or_create(name='CSE (Data Science)')
vinod, _ = Faculty.objects.update_or_create(
    faculty_id='AI00788',
    defaults={
        'name': 'Dr. Vinod Krishna M Savadi',
        'branch': vinod_branch,
        'department': 'CSE (Data Science)',
        'cabin_no': '',  # Not provided in the source timetable.
    },
)

vinod_slots = [
    (3, '09:40 - 10:35', 'Environ Studies', 'AI09 2F14-LH'),
    (3, '03:30 - 04:25', 'EVS (online)', 'AI09 2F14-LH'),
]
for day, slot, subject, room in vinod_slots:
    TimetableSlot.objects.update_or_create(
        faculty=vinod,
        day_of_week=day,
        time_slot=slot,
        defaults={'subject_code': subject, 'room_no': room, 'is_busy': True},
    )

# Ms. Vinutha's timetable from the supplied faculty schedule.
vinutha_branch, _ = Branch.objects.get_or_create(name='AI & ML')
vinutha, _ = Faculty.objects.update_or_create(
    faculty_id='AI01146',
    defaults={
        'name': 'Ms. Vinutha',
        'designation': 'Assistant Professor',
        'branch': vinutha_branch,
        'department': 'AI & ML, CSE (Data Science)',
        'cabin_no': '',  # Not provided in the source timetable.
    },
)

vinutha_slots = [
    # Monday
    (0, '08:45 - 09:40', 'SML Lab B1 7A', 'AI09 2F08-LH'),
    (0, '09:40 - 10:35', 'SML Lab B1 7A', 'AI09 2F08-LH'),
    (0, '10:50 - 11:45', 'ToC 5A', 'AI09 2F12-LH'),
    (0, '11:45 - 12:40', 'ToC 5A', 'AI09 2F12-LH'),
    (0, '02:35 - 03:30', 'ToC 5B', 'AI09 2F13-LH'),
    (0, '03:30 - 04:25', 'ToC 5B', 'AI09 2F13-LH'),
    # Tuesday
    (1, '08:45 - 09:40', 'ToC 5B', 'AI09 2F13-LH'),
    (1, '09:40 - 10:35', 'ToC 5B', 'AI09 2F13-LH'),
    # Wednesday
    (2, '08:45 - 09:40', 'SML Lab B2 7A', 'AI09 2F08-LH'),
    (2, '09:40 - 10:35', 'SML Lab B2 7A', 'AI09 2F08-LH'),
    (2, '10:50 - 11:45', 'Operating Systems 3B', 'AI09 3F03-LH'),
    (2, '11:45 - 12:40', 'ToC 5A', 'AI09 2F12-LH'),
    # Thursday
    (3, '08:45 - 09:40', 'DLRL Lab B1 7B', 'AI09 1F26-LH'),
    (3, '09:40 - 10:35', 'DLRL Lab B1 7B', 'AI09 1F26-LH'),
    (3, '10:50 - 11:45', 'ToC 5A', 'AI09 2F12-LH'),
    (3, '01:40 - 02:35', 'Operating Systems 3B', 'AI09 3F03-LH'),
    # Friday
    (4, '08:45 - 09:40', 'DLRL Lab B2 7B', 'AI09 1F26-LH'),
    (4, '09:40 - 10:35', 'DLRL Lab B2 7B', 'AI09 1F26-LH'),
    (4, '10:50 - 11:45', 'ToC 5A', 'AI09 2F12-LH'),
    (4, '11:45 - 12:40', 'ToC 5B', 'AI09 2F13-LH'),
    (4, '02:35 - 03:30', 'Operating Systems 3B', 'AI09 3F03-LH'),
    # Saturday
    (5, '08:45 - 09:40', 'OS SH 3B', 'AI09 3F03-LH'),
    (5, '09:40 - 10:35', 'OS SH 3B', 'AI09 3F03-LH'),
]
for day, slot, subject, room in vinutha_slots:
    TimetableSlot.objects.update_or_create(
        faculty=vinutha,
        day_of_week=day,
        time_slot=slot,
        defaults={'subject_code': subject, 'room_no': room, 'is_busy': True},
    )

# Mr. Yogesh Dixit's timetable from the supplied faculty schedule.
yogesh_branch, _ = Branch.objects.get_or_create(name='CSE (Data Science)')
yogesh, _ = Faculty.objects.update_or_create(
    faculty_id='AI00592',
    defaults={
        'name': 'Mr. Yogesh Dixit',
        'branch': yogesh_branch,
        'department': 'CSE (Data Science)',
        'cabin_no': '',  # Not provided in the source timetable.
    },
)

yogesh_slots = [
    (1, '01:40 - 02:35', 'Business Analytics', 'AI09 2F08-LH'),
    (2, '11:45 - 12:40', 'Business Analytics', 'AI09 2F08-LH'),
    (4, '10:50 - 11:45', 'Business Analytics', 'AI09 2F08-LH'),
]
for day, slot, subject, room in yogesh_slots:
    TimetableSlot.objects.update_or_create(
        faculty=yogesh,
        day_of_week=day,
        time_slot=slot,
        defaults={'subject_code': subject, 'room_no': room, 'is_busy': True},
    )

# Mr. Ranjan Kumar's timetable from the supplied faculty schedule.
ranjan_branch, _ = Branch.objects.get_or_create(name='AI & ML')
ranjan, _ = Faculty.objects.update_or_create(
    faculty_id='AI01515',
    defaults={
        'name': 'Mr. Ranjan Kumar',
        'branch': ranjan_branch,
        'department': 'AI & ML, CSE (Data Science)',
        'cabin_no': '',  # Not provided in the source timetable.
    },
)

ranjan_slots = [
    # Monday
    (0, '10:50 - 11:45', 'SEPM 5A CSE DS', 'AI09 2F14-LH'),
    (0, '01:40 - 02:35', 'SEPM 5B AI ML', 'AI09 2F13-LH'),
    # Tuesday
    (1, '09:40 - 10:35', 'SEPM 5A CSE DS', 'AI09 2F14-LH'),
    (1, '11:45 - 12:40', 'SEPM 5A AI ML', 'AI09 2F12-LH'),
    (1, '02:35 - 03:30', 'SEPM 5B AI ML', 'AI09 2F13-LH'),
    # Wednesday
    (2, '08:45 - 09:40', 'CN Lab B1 5B', 'AI09 2F13-LH'),
    (2, '09:40 - 10:35', 'CN Lab B1 5B', 'AI09 2F13-LH'),
    # Thursday
    (3, '08:45 - 09:40', 'SEPM 5A CSE DS', 'AI09 2F14-LH'),
    (3, '09:40 - 10:35', 'SEPM 5A AI ML', 'AI09 2F12-LH'),
    (3, '11:45 - 12:40', 'SEPM 5B AI ML', 'AI09 2F13-LH'),
    (3, '03:30 - 04:25', 'DV Lab 5B', 'AI09 2F13-LH'),
    (3, '04:25 - 05:20', 'DV Lab 5B', 'AI09 2F13-LH'),
    # Friday
    (4, '08:45 - 09:40', 'CN Lab B2 5B', 'AI09 2F13-LH'),
    (4, '09:40 - 10:35', 'CN Lab B2 5B', 'AI09 2F13-LH'),
    (4, '11:45 - 12:40', 'SEPM 5A AI ML', 'AI09 2F12-LH'),
    (4, '01:40 - 02:35', 'DV Lab 5A', 'AI09 2F12-LH'),
    (4, '02:35 - 03:30', 'DV Lab 5A', 'AI09 2F12-LH'),
]
for day, slot, subject, room in ranjan_slots:
    TimetableSlot.objects.update_or_create(
        faculty=ranjan,
        day_of_week=day,
        time_slot=slot,
        defaults={'subject_code': subject, 'room_no': room, 'is_busy': True},
    )

# Dr. Gowrishankar S's timetable from the supplied faculty schedule.
gowrishankar_branch, _ = Branch.objects.get_or_create(name='AI & ML')
gowrishankar, _ = Faculty.objects.update_or_create(
    faculty_id='AI01587',
    defaults={
        'name': 'Dr. Gowrishankar S',
        'branch': gowrishankar_branch,
        'department': 'AI & ML, Biotechnology',
        'cabin_no': '',  # Not provided in the source timetable.
    },
)

gowrishankar_slots = [
    # Monday
    (0, '09:40 - 10:35', 'Computer Networks 5B', 'AI09 2F13-LH'),
    (0, '01:40 - 02:35', 'EDA Lab 3B', 'AI09 3F03-LH'),
    (0, '02:35 - 03:30', 'EDA Lab 3B', 'AI09 3F03-LH'),
    # Tuesday
    (1, '08:45 - 09:40', 'Python Prog IBBTT305', '4F26'),
    # Wednesday
    (2, '08:45 - 09:40', 'CN Lab B1 5B', 'AI09 2F13-LH'),
    (2, '09:40 - 10:35', 'CN Lab B1 5B', 'AI09 2F13-LH'),
    # Thursday
    (3, '10:50 - 11:45', 'Computer Networks 5B', 'AI09 2F13-LH'),
    (3, '02:35 - 03:30', 'Python Prog IBBTT305', '4F26'),
    (3, '03:30 - 04:25', 'Python Prog IBBTT305', '4F26'),
    # Friday
    (4, '08:45 - 09:40', 'CN Lab B2 5B', 'AI09 2F13-LH'),
    (4, '09:40 - 10:35', 'CN Lab B2 5B', 'AI09 2F13-LH'),
    (4, '10:50 - 11:45', 'Computer Networks 5B', 'AI09 2F13-LH'),
]
for day, slot, subject, room in gowrishankar_slots:
    TimetableSlot.objects.update_or_create(
        faculty=gowrishankar,
        day_of_week=day,
        time_slot=slot,
        defaults={
            'subject_code': subject,
            'section': '3rd Sem' if 'Python Prog' in subject else '',
            'room_no': room,
            'is_busy': True,
        },
    )

# Assistant Professor Praveen Arokia Raj's timetable from the supplied schedule.
praveen_branch, _ = Branch.objects.get_or_create(name='CSE (Data Science)')
praveen, _ = Faculty.objects.update_or_create(
    faculty_id='AI01093',
    defaults={
        'name': 'Praveen Arokia Raj',
        'designation': 'Assistant Professor',
        'branch': praveen_branch,
        'department': 'CSE (Data Science)',
        'cabin_no': '',  # Not provided in the source timetable.
    },
)

praveen_slots = [
    # Monday
    (0, '09:40 - 10:35', 'AI_R', '4F02', ''),
    (0, '10:50 - 11:45', 'AI_Q', '4F01', ''),
    (0, '03:30 - 04:25', 'AI_S', '4F03', ''),
    (0, '04:25 - 05:20', 'AI_P', '3F20', ''),
    # Tuesday
    (1, '09:40 - 10:35', 'AI_R', '4F02', ''),
    (1, '02:35 - 03:30', 'DV Lab 5DS B2', '', '5DS Batch 2'),
    (1, '03:30 - 04:25', 'DV Lab 5DS B2', '', '5DS Batch 2'),
    # Wednesday
    (2, '09:40 - 10:35', 'AI_P', '3F20', ''),
    (2, '11:45 - 12:40', 'GDS', '', ''),
    # Thursday
    (3, '08:45 - 09:40', 'DLRL Lab', '', ''),
    (3, '09:40 - 10:35', 'DLRL Lab', '', ''),
    (3, '10:50 - 11:45', 'AI_Q', '4F01', ''),
    (3, '11:45 - 12:40', 'AI_P', '3F20', ''),
    (3, '01:40 - 02:35', 'Project Hour', '', ''),
    (3, '02:35 - 03:30', 'Project Hour', '', ''),
    # Friday
    (4, '08:45 - 09:40', 'DLRL Lab', '', ''),
    (4, '09:40 - 10:35', 'DLRL Lab / GDS', '', ''),
    (4, '10:50 - 11:45', 'AI_Q', '4F01', ''),
    (4, '01:40 - 02:35', 'AI_R', '4F02', ''),
    (4, '02:35 - 03:30', 'AI_S', '4F03', ''),
    # Saturday
    (5, '01:40 - 02:35', 'AI_Q', '4F01', ''),
    (5, '03:30 - 04:25', 'AI_P', '3F20', ''),
]
for day, slot, subject, room, section in praveen_slots:
    TimetableSlot.objects.update_or_create(
        faculty=praveen,
        day_of_week=day,
        time_slot=slot,
        defaults={
            'subject_code': subject,
            'section': section,
            'room_no': room,
            'is_busy': True,
        },
    )

# Ms. Nandita T's timetable from the supplied faculty schedule.
nandita_branch, _ = Branch.objects.get_or_create(name='AI & ML')
nandita, _ = Faculty.objects.update_or_create(
    faculty_id='AI01531',
    defaults={
        'name': 'Ms. Nandita T',
        'branch': nandita_branch,
        'department': 'AI & ML, CSE (Data Science)',
        'cabin_no': '',  # Not provided in the source timetable.
    },
)

nandita_slots = [
    # Monday: CN Lab B1, section 5A CSE (Data Science).
    (0, '01:40 - 02:35', 'CN Lab (B1)', 'AI09 2F14-LH', '5A'),
    (0, '02:35 - 03:30', 'CN Lab (B1)', 'AI09 2F14-LH', '5A'),
    # Tuesday: DLRL Lab B1 for 7A AI & ML and CN Lab B2 for 5A CSE (Data Science).
    (1, '08:45 - 09:40', 'DLRL Lab (B1)', 'AI09 1F25-LH', '7A'),
    (1, '09:40 - 10:35', 'DLRL Lab (B1)', 'AI09 1F25-LH', '7A'),
    (1, '10:50 - 11:45', 'CN Lab (B2)', 'AI09 2F14-LH', '5A'),
    (1, '11:45 - 12:40', 'CN Lab (B2)', 'AI09 2F14-LH', '5A'),
    # Wednesday: Operating Systems and its additional period.
    (2, '08:45 - 09:40', 'Operating Systems', 'AI09 3F08-LH', '3A'),
    (2, '11:45 - 12:40', 'Operating Systems', 'AI09 3F08-LH', '3A'),
    # Thursday: DLRL Lab B2, Operating Systems, and Project Management with Git lab.
    (3, '08:45 - 09:40', 'DLRL Lab (B2)', 'AI09 1F25-LH', '7A'),
    (3, '09:40 - 10:35', 'DLRL Lab (B2)', 'AI09 1F25-LH', '7A'),
    (3, '11:45 - 12:40', 'Operating Systems', 'AI09 3F08-LH', '3A'),
    (3, '01:40 - 02:35', 'Project Mgmt with Git (lab)', 'AI09 3F01-LH', '3A'),
    (3, '02:35 - 03:30', 'Project Mgmt with Git (lab)', 'AI09 3F01-LH', '3A'),
    # Friday: Project Management with Git lab for CSE (Data Science).
    (4, '08:45 - 09:40', 'Project Mgmt with Git (lab)', 'AI09 3F08-LH', '3A'),
    (4, '09:40 - 10:35', 'Project Mgmt with Git (lab)', 'AI09 3F08-LH', '3A'),
    # Saturday: OS shared class for CSE (Data Science).
    (5, '08:45 - 09:40', 'OS (SH)', 'AI09 3F08-LH', '3A'),
    (5, '09:40 - 10:35', 'OS (SH)', 'AI09 3F08-LH', '3A'),
]
for day, slot, subject, room, section in nandita_slots:
    TimetableSlot.objects.update_or_create(
        faculty=nandita,
        day_of_week=day,
        time_slot=slot,
        defaults={
            'subject_code': subject,
            'section': section,
            'room_no': room,
            'is_busy': True,
        },
    )

# Ms. Surbhi's timetable from the supplied faculty schedule.
surbhi_branch, _ = Branch.objects.get_or_create(name='AI & ML')
surbhi, _ = Faculty.objects.update_or_create(
    faculty_id='AI00822',
    defaults={
        'name': 'Ms. Surbhi',
        'branch': surbhi_branch,
        'department': 'AI & ML, CSE (Data Science)',
        'cabin_no': '',  # Not provided in the source timetable.
    },
)

surbhi_slots = [
    # Monday: SML Lab B1 (7A CSE Data Science) and DSA Lab (3A CSE Data Science).
    (0, '08:45 - 09:40', 'SML Lab (B1)', 'AI09 2F08-LH', '7A'),
    (0, '09:40 - 10:35', 'SML Lab (B1)', 'AI09 2F08-LH', '7A'),
    (0, '01:40 - 02:35', 'DSA Lab (B1/B2)', 'AI09 3F08-LH', '3A'),
    (0, '02:35 - 03:30', 'DSA Lab (B1/B2)', 'AI09 3F08-LH', '3A'),
    # Tuesday: DSA lab, Big Data Analytics, and Exploratory Data Analysis.
    (1, '08:45 - 09:40', 'DSA Lab (B1/B2)', 'AI09 3F01-LH', '3A'),
    (1, '09:40 - 10:35', 'DSA Lab (B1/B2)', 'AI09 3F01-LH', '3A'),
    (1, '11:45 - 12:40', 'Big Data Analytics (elective)', 'AI09 1F25-LH', '7A'),
    (1, '11:45 - 12:40', 'Big Data Analytics (elective)', 'AI09 1F26-LH', '7B'),
    (1, '01:40 - 02:35', 'Exploratory Data Analysis (elective)', 'AI09 2F12-LH', '5A'),
    (1, '02:35 - 03:30', 'Exploratory Data Analysis (elective)', 'AI09 2F12-LH', '5A'),
    (1, '01:40 - 02:35', 'Exploratory Data Analysis (elective)', 'AI09 2F13-LH', '5B'),
    (1, '02:35 - 03:30', 'Exploratory Data Analysis (elective)', 'AI09 2F13-LH', '5B'),
    # Wednesday: SML Lab B2, DSA, and concurrent Big Data Analytics sections.
    (2, '08:45 - 09:40', 'SML Lab (B2)', 'AI09 2F08-LH', '7A'),
    (2, '09:40 - 10:35', 'SML Lab (B2)', 'AI09 2F08-LH', '7A'),
    (2, '10:50 - 11:45', 'DSA', 'AI09 3F01-LH', '3A'),
    (2, '11:45 - 12:40', 'DSA', 'AI09 3F01-LH', '3A'),
    (2, '11:45 - 12:40', 'Big Data Analytics (elective)', 'AI09 1F25-LH', '7A'),
    (2, '11:45 - 12:40', 'Big Data Analytics (elective)', 'AI09 1F26-LH', '7B'),
    # Thursday: ML-II Lab B2, DSA, Big Data Analytics, and EDA electives.
    (3, '08:45 - 09:40', 'ML-II Lab (B2)', 'AI09 1F26-LH', '7B'),
    (3, '09:40 - 10:35', 'ML-II Lab (B2)', 'AI09 1F26-LH', '7B'),
    (3, '10:50 - 11:45', 'DSA', 'AI09 3F01-LH', '3A'),
    (3, '11:45 - 12:40', 'Big Data Analytics (elective)', 'AI09 1F25-LH', '7A'),
    (3, '01:40 - 02:35', 'Exploratory Data Analysis (elective)', 'AI09 2F12-LH', '5A'),
    (3, '02:35 - 03:30', 'Exploratory Data Analysis (elective)', 'AI09 2F12-LH', '5B'),
    # Friday: ML-II Lab B1, DSA Lab section 3B, and overlapping Big Data Analytics.
    (4, '08:45 - 09:40', 'ML-II Lab (B1)', 'AI09 1F26-LH', '7B'),
    (4, '09:40 - 10:35', 'ML-II Lab (B1)', 'AI09 1F26-LH', '7B'),
    (4, '10:50 - 11:45', 'DSA Lab (B1/B2)', 'AI09 3F03-LH', '3B'),
    (4, '11:45 - 12:40', 'DSA Lab (B1/B2)', 'AI09 3F03-LH', '3B'),
    (4, '11:45 - 12:40', 'Big Data Analytics (elective)', 'AI09 1F26-LH', '7B'),
    # Saturday: DSA shared class.
    (5, '10:50 - 11:45', 'DSA (SH)', 'AI09 3F01-LH', '3A'),
    (5, '11:45 - 12:40', 'DSA (SH)', 'AI09 3F01-LH', '3A'),
]
for day, slot, subject, room, section in surbhi_slots:
    TimetableSlot.objects.update_or_create(
        faculty=surbhi,
        day_of_week=day,
        time_slot=slot,
        subject_code=subject,
        section=section,
        defaults={
            'room_no': room,
            'is_busy': True,
        },
    )

# Apply the faculty designation defaults and the requested exceptions.
designation_overrides = {
    'AI01531': 'Teaching Assistant',  # Ms. Nandita T
    'AI00378': 'Associate Professor',  # Dr. Kavitha Nair R
    'AI00355': 'Professor and HOD',  # Dr. Vijay Shekar S S
    'AI01587': 'Associate Professor',  # Dr. Gowrishankar S
}
Faculty.objects.exclude(faculty_id__in=designation_overrides).update(
    designation='Assistant Professor',
)
for faculty_id, designation in designation_overrides.items():
    Faculty.objects.filter(faculty_id=faculty_id).update(designation=designation)

# Seed account logins for all faculty profiles; existing passwords remain unchanged.
for faculty in Faculty.objects.all():
    ensure_faculty_account(faculty)
ensure_default_admin_account()

# Populate each timetable row's section from its class label where available.
for slot in TimetableSlot.objects.select_related('faculty').all():
    if slot.section:
        continue
    sections = list(dict.fromkeys(re.findall(r'\b\d{1,2}[A-Z]\b', slot.subject_code.upper())))
    section = '/'.join(sections) if sections else ''
    if section:
        TimetableSlot.objects.filter(pk=slot.pk).update(section=section)

print("Seeded sample Faculty and TimetableSlot records into MySQL.")
