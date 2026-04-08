from django.db import models
from django.conf import settings # 🔥 Added this for the Feedback model
from .utils import auto_translate_model_fields

# Create your models here.
class State(models.Model):
    name = models.CharField(max_length=100, unique=True)
    name_hi = models.CharField(max_length=100, blank=True)
    name_ur = models.CharField(max_length=100, blank=True)
    
    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        auto_translate_model_fields(self, ['name'])
        super().save(*args, **kwargs)

# ==========================================
# NEW APP INFO MODELS
# ==========================================
class AboutUs(models.Model):
    description = models.TextField(help_text="Write your app description here.")
    website_link = models.URLField(blank=True, null=True, help_text="Optional link to your website")
    contact_email = models.EmailField(blank=True, null=True, help_text="Optional support email")
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "About Us"

    def __str__(self):
        return "About Us Content (Edit this to update the app)"

class Feedback(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name_plural = "User Feedback"

    def __str__(self):
        return f"Feedback from {self.user.username}"