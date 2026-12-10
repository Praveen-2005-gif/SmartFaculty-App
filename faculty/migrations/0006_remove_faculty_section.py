from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('faculty', '0005_faculty_designation'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='faculty',
            name='section',
        ),
    ]
