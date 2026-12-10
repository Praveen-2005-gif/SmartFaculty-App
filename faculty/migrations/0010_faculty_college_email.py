from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [('faculty', '0009_populate_faculty_designations')]

    operations = [
        migrations.AddField(
            model_name='faculty',
            name='college_email',
            field=models.EmailField(blank=True, default='', max_length=254),
        ),
    ]
