from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="Profile",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(default="Karlo", max_length=100)),
                ("bio", models.CharField(blank=True, default="Learning, building, and improving every day.", max_length=220)),
                ("workplace", models.CharField(blank=True, default="Student", max_length=120)),
                ("education", models.CharField(blank=True, default="College", max_length=160)),
                ("location", models.CharField(blank=True, default="Philippines", max_length=120)),
                ("profile_picture", models.ImageField(blank=True, null=True, upload_to="profile_pictures/")),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
        ),
    ]
