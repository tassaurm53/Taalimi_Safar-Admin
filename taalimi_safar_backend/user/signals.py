from django.db.models.signals import post_save
from django.dispatch import receiver
from accounts.models import User
from .models import UserProfile

@receiver(post_save, sender=User)
def manage_user_profile(sender, instance, created, **kwargs):
    # This runs only once when a new User account is created
    if created:
        # We use get_or_create so it NEVER crashes if a profile already exists
        UserProfile.objects.get_or_create(
            user=instance,
            defaults={
                # This default is only applied if the profile is brand new
                'custom_username': f"user_{instance.id}"
            }
        )