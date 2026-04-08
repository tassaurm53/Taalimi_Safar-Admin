import random
import string
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
from datetime import timedelta

class User(AbstractUser):
    # Using email as the primary unique identifier
    email = models.EmailField(unique=True, db_index=True)
    
    # Custom ID for internal/display purposes (e.g., test123)
    user_id = models.CharField(max_length=15, unique=True, blank=True)
    
    is_verified = models.BooleanField(default=False)
    # 🔥 REMOVED: created_at (AbstractUser already provides 'date_joined')

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def save(self, *args, **kwargs):
        if not self.id:
            self.is_active = True 

        if not self.user_id:
            email_prefix = self.email.split('@')[0]
            clean_prefix = email_prefix[:4] if len(email_prefix) >= 2 else "user"
            random_digits = ''.join(random.choices(string.digits, k=4))
            self.user_id = f"{clean_prefix}{random_digits}"

        super().save(*args, **kwargs)

    def __str__(self):
        return self.email


class OTP(models.Model):
    PURPOSE_CHOICES = (
        ('signup', 'Signup'),
        ('reset', 'Password Reset'),
    )

    email = models.EmailField(db_index=True)
    otp = models.CharField(max_length=6)
    purpose = models.CharField(max_length=20, choices=PURPOSE_CHOICES)
    expires_at = models.DateTimeField()
    is_used = models.BooleanField(default=False)
    # 🔥 REMOVED: attempts (It was unused in your views/logic)
    created_at = models.DateTimeField(auto_now_add=True)

    def is_expired(self):
        return timezone.now() > self.expires_at

    @staticmethod
    def create_otp(email, purpose):
        # Delete old unused OTPs to keep database clean
        OTP.objects.filter(email=email, purpose=purpose, is_used=False).delete()
        
        otp_code = str(random.randint(100000, 999999))
        expiry = timezone.now() + timedelta(minutes=5)
        
        return OTP.objects.create(
            email=email,
            otp=otp_code,
            purpose=purpose,
            expires_at=expiry
        )

    def __str__(self):
        return f"{self.email} | {self.otp} | {self.purpose}"