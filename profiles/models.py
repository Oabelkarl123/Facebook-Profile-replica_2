from django.db import models

class Profile(models.Model):
    name = models.CharField(max_length=100, default="Karlo")
    bio = models.CharField(max_length=220, blank=True, default="Learning, building, and improving every day.")
    workplace = models.CharField(max_length=120, blank=True, default="Student")
    education = models.CharField(max_length=160, blank=True, default="College")
    location = models.CharField(max_length=120, blank=True, default="Philippines")
    profile_picture = models.ImageField(upload_to="profile_pictures/", blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)
    profile_picture_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name
