from django.db import models

class Profile(models.Model):
    name = models.CharField(max_length=100, default="Karlo")
    bio = models.CharField(max_length=220, blank=True, default="Nc.")
    workplace = models.CharField(max_length=120, blank=True, default="CK")
    education = models.CharField(max_length=160, blank=True, default="College")
    location = models.CharField(max_length=120, blank=True, default="Philippines")
    profile_picture = models.ImageField(upload_to="profile_pictures/", blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)
    

    def __str__(self):
        return self.name
