from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('faculty', '0004_branch_catalog'),
    ]

    operations = [
        migrations.AddField(
            model_name='faculty',
            name='designation',
            field=models.CharField(blank=True, max_length=100),
        ),
    ]
