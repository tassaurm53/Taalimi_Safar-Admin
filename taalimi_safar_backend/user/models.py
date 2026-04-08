from django.db import models
from django.core.validators import RegexValidator
from django.utils import timezone
from datetime import timedelta
from django.core.exceptions import ValidationError
from django.db.models.signals import post_save
from django.dispatch import receiver
from accounts.models import User

username_validator = RegexValidator(
    regex=r'^[\w-]+$',
    message='Username can only contain letters, numbers, underscores, and hyphens.'
)

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(blank=True, null=True)
    
    # Demographics
    full_name = models.CharField(max_length=255, blank=True, null=True)
    gender = models.CharField(max_length=20, blank=True, null=True)
    dob = models.DateField(blank=True, null=True)
    qualification = models.CharField(max_length=255, blank=True, null=True)
    degree = models.CharField(max_length=255, blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # App-specific profile details
    custom_username = models.CharField(
        max_length=50,
        unique=True,
        validators=[username_validator],
        help_text="Required. Letters, digits, underscore, hyphens only.",
        blank=True,
        null=True
    )

    profile_pic = models.ImageField(upload_to="profile_pics/", null=True, blank=True)
    last_username_update = models.DateTimeField(null=True, blank=True)
    total_points = models.IntegerField(default=0)

    def clean(self):
        if self.pk:
            old_profile = UserProfile.objects.get(pk=self.pk)
            if old_profile.custom_username != self.custom_username:
                if self.last_username_update and timezone.now() < self.last_username_update + timedelta(days=60):
                    raise ValidationError("You can only change your username once every 60 days.")
                self.last_username_update = timezone.now()

        # Force username to lowercase
        if self.custom_username:
            self.custom_username = self.custom_username.lower()

        # NEW profiles 
        if not self.custom_username:
            self.custom_username = f"user_{self.user.id}"
            
        super().clean()
    
    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.custom_username or f"user_{self.user.id}"
    

class PointTransaction(models.Model):
    class ActionType(models.TextChoices):
        DAILY_LOGIN = 'daily_login' , 'DAILY LOGIN BONUS'
        QUIZ_WON = 'quiz_won' , 'Quiz Completion'
        GIFT_REDEEMED = 'gift_redeemed' , 'Redeemed a Gift'
        QUESTION_ASKED = 'question_asked', 'Asked a Question'
        ANSWER_GIVEN = 'answer_given', 'Answer Given'

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='point_history')
    amount  = models.IntegerField(help_text="Positive (+10) for earned, Negative (-50) for spent.")
    action_type = models.CharField(max_length=20, choices=ActionType.choices)
    timestamp = models.DateTimeField(auto_now_add=True)
    description = models.CharField(max_length=255, blank=True)

    def save(self, *args, **kwargs):
        is_new = self.pk is None
        super().save(*args, **kwargs)

        if is_new:
            profile, _ = UserProfile.objects.get_or_create(user=self.user)
            profile.total_points += self.amount
            profile.save()

    def __str__(self):
        return f"{self.user.username} | {self.amount} pts | {self.action_type}"
        

class DailyLoginTracker(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    last_login_date = models.DateField(default=timezone.now)

    def __str__(self):
        return f"{self.user.username} - Last login: {self.last_login_date}"