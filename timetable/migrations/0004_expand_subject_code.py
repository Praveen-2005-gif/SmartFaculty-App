from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('timetable', '0003_timetableslot_section'),
    ]

    operations = [
        migrations.AlterField(
            model_name='timetableslot',
            name='subject_code',
            field=models.CharField(blank=True, max_length=40),
        ),
    ]
