from django.db import migrations, models


DESIGNATION_OVERRIDES = {
    'AI01531': 'Teaching Assistant',
    'AI00378': 'Associate Professor',
    'AI00355': 'Professor and HOD',
    'AI01587': 'Associate Professor',
}


def set_faculty_designations(apps, schema_editor):
    Faculty = apps.get_model('faculty', 'Faculty')
    Faculty.objects.all().update(designation='Assistant Professor')
    for faculty_id, designation in DESIGNATION_OVERRIDES.items():
        Faculty.objects.filter(faculty_id=faculty_id).update(designation=designation)


class Migration(migrations.Migration):

    dependencies = [
        ('faculty', '0007_appointment_completed_status'),
    ]

    operations = [
        migrations.AlterField(
            model_name='faculty',
            name='designation',
            field=models.CharField(
                blank=True,
                default='Assistant Professor',
                max_length=100,
            ),
        ),
        migrations.RunPython(set_faculty_designations, migrations.RunPython.noop),
    ]
