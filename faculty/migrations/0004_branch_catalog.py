from django.db import migrations, models
import django.db.models.deletion


def create_branches_for_existing_faculty(apps, schema_editor):
    Faculty = apps.get_model('faculty', 'Faculty')
    Branch = apps.get_model('faculty', 'Branch')
    for faculty in Faculty.objects.all().iterator():
        name = (faculty.branch or 'CSE').strip() or 'CSE'
        branch, _ = Branch.objects.get_or_create(name=name)
        Faculty.objects.filter(pk=faculty.pk).update(branch_record_id=branch.pk)


class Migration(migrations.Migration):

    dependencies = [('faculty', '0003_faculty_branch_faculty_registration_code_and_more')]

    operations = [
        migrations.CreateModel(
            name='Branch',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=80, unique=True)),
            ],
        ),
        migrations.AddField(
            model_name='faculty',
            name='branch_record',
            field=models.ForeignKey(null=True, on_delete=django.db.models.deletion.PROTECT, related_name='faculties', to='faculty.branch'),
        ),
        migrations.RunPython(create_branches_for_existing_faculty, migrations.RunPython.noop),
        migrations.RemoveField(model_name='faculty', name='branch'),
        migrations.RenameField(model_name='faculty', old_name='branch_record', new_name='branch'),
        migrations.AlterField(
            model_name='faculty',
            name='branch',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='faculties', to='faculty.branch'),
        ),
    ]
