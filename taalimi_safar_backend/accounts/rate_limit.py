from datetime import datetime, timedelta
from django.utils import timezone
from .models import OTP

def check_limit(email):
    five_min_ago = timezone.now() - timedelta(minutes=5)
    recent = OTP.objects.filter(email=email, created_at__gte=five_min_ago)
    return recent.count() < 5