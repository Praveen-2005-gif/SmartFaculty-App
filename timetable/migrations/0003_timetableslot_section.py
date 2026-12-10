from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('timetable', '0002_saturday_timetable_slots'),
    ]

    operations = [
        migrations.AddField(
            model_name='timetableslot',
            name='section',
            field=models.CharField(blank=True, max_length=30),
        ),
    ]
