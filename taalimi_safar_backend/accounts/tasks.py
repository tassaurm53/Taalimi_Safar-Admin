from celery import shared_task
from .utils import send_otp_email

@shared_task
def send_otp_email_task(email, otp):
    send_otp_email(email, otp)