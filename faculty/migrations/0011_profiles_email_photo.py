from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('faculty', '0010_faculty_college_email')]

    operations = [
        migrations.AddField(
            model_name='studentprofile',
            name='email',
            field=models.EmailField(blank=True, max_length=254),
        ),
        migrations.AddField(
            model_name='studentprofile',
            name='photo',
            field=models.FileField(blank=True, null=True, upload_to='profile_photos/students/'),
        ),
        migrations.AddField(
            model_name='faculty',
            name='photo',
            field=models.FileField(blank=True, null=True, upload_to='profile_photos/faculty/'),
        ),
    ]
