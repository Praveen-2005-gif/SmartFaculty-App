from django.db import migrations


DESIGNATION_OVERRIDES = {
    'AI01531': 'Teaching Assistant',
    'AI00378': 'Associate Professor',
    'AI00355': 'Professor and HOD',
    'AI01587': 'Associate Professor',
}


def populate_designations(apps, schema_editor):
    Faculty = apps.get_model('faculty', 'Faculty')
    Faculty.objects.filter(designation__isnull=True).update(designation='Assistant Professor')
    Faculty.objects.filter(designation='').update(designation='Assistant Professor')
    for faculty_id, designation in DESIGNATION_OVERRIDES.items():
        Faculty.objects.filter(faculty_id=faculty_id).update(designation=designation)


class Migration(migrations.Migration):
    dependencies = [('faculty', '0008_set_faculty_designations')]

    operations = [migrations.RunPython(populate_designations, migrations.RunPython.noop)]
