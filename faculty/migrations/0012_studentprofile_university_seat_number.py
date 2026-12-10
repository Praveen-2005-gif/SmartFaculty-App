from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('faculty', '0011_profiles_email_photo')]

    operations = [
        migrations.AddField(
            model_name='studentprofile',
            name='university_seat_number',
            field=models.CharField(blank=True, default='', max_length=30),
        ),
    ]
