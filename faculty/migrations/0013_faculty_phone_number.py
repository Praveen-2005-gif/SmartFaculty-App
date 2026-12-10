from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('faculty', '0012_studentprofile_university_seat_number')]

    operations = [
        migrations.AddField(
            model_name='faculty',
            name='phone_number',
            field=models.CharField(blank=True, default='', max_length=20),
        ),
    ]
