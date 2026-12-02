from django.db import models
from django.contrib.auth.models import User
class CelestialObject(models.Model):
    name = models.CharField(max_length=120)
    category = models.CharField(max_length=40, choices=[
        ("Planet", "Planet"), ("Moon", "Moon"), ("Star", "Star"),
        ("Galaxy", "Galaxy"), ("Dwarf Planet", "Dwarf Planet"),
        ("Asteroid", "Asteroid"), ("Comet", "Comet"),
    ])
    description = models.TextField()
    distance = models.CharField(max_length=100, blank=True)
    diameter = models.CharField(max_length=100, blank=True)
    image_url = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    def __str__(self): return f"{self.name} ({self.category})"
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    image = models.ImageField(upload_to="profiles/", blank=True, null=True)
    bio = models.CharField(max_length=220, blank=True)
    def __str__(self): return f"{self.user.username}'s profile"
class Inquiry(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=120)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.subject
