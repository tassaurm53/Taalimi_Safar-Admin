from rest_framework_simplejwt.tokens import RefreshToken
from django.core.mail import EmailMultiAlternatives
from django.conf import settings


def get_tokens(user):
    refresh = RefreshToken.for_user(user)
    return {
        "refresh": str(refresh),
        "access": str(refresh.access_token)
    }



# Professional OTP Email
def send_otp_email(email, otp):
    subject = "Verify Your Account - Taalimi Safar"
    text_content = f"Your OTP is {otp}"
    html_content = f"""
    <div style="background:#f4f6f8;padding:40px 0;font-family:Arial;">
        <div style="max-width:500px;margin:auto;background:#ffffff;border-radius:12px;padding:30px;text-align:center;box-shadow:0 4px 10px rgba(0,0,0,0.05);">
            <h2 style="color:#2E7D32;margin-bottom:10px;">🎓 Taalimi Safar</h2>
            <p style="color:#555;font-size:14px;">Welcome! Please verify your email</p>
            <hr style="margin:20px 0;">
            <p style="font-size:16px;color:#333;">Use the OTP below to continue:</p>
            <div style="font-size:32px;font-weight:bold;letter-spacing:10px;margin:25px 0;color:#000;">{otp}</div>
            <p style="color:#777;font-size:14px;">This OTP will expire in <b>5 minutes</b>.</p>
            <a href="#" style="display:inline-block;margin-top:20px;background:#2E7D32;color:white;padding:12px 25px;border-radius:6px;text-decoration:none;font-size:14px;">Verify Now</a>
            <hr style="margin:30px 0;">
            <p style="font-size:12px;color:#999;">If you didn’t request this, you can safely ignore this email.</p>
            <p style="font-size:12px;color:#bbb;">© 2026 Taalimi Safar. All rights reserved.</p>
        </div>
    </div>
    """
    msg = EmailMultiAlternatives(subject, text_content, settings.DEFAULT_FROM_EMAIL, [email])
    msg.attach_alternative(html_content, "text/html")
    msg.send()