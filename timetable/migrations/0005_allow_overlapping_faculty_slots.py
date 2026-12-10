from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('timetable', '0004_expand_subject_code'),
    ]

    operations = [
        migrations.AlterUniqueTogether(
            name='timetableslot',
            unique_together=set(),
        ),
    ]
