from django.db import migrations, models

class Migration(migrations.Migration):
    dependencies = [
        ('ILES_app', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='weeklylog',
            name='is_late',
            field=models.BooleanField(default=False),
        ),
        migrations.AddField(
            model_name='weeklylog',
            name='late_reason',
            field=models.TextField(blank=True),
        ),
    ]