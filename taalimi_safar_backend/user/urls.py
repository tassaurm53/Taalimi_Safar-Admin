from django.urls import path , include
from .views import (
    SignupView, VerifyOTPView, LoginView, LogoutView, 
    ForgotPasswordView, ResetPasswordView, ProfileView, DailyLoginRewardView, ResendOTPView
)

urlpatterns = [
    # Auth
    path('signup/', SignupView.as_view(), name='signup'),
    path('verify-otp/', VerifyOTPView.as_view(), name='verify-otp'),
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('forgot-password/', ForgotPasswordView.as_view(), name='forgot-password'),
    path('reset-password/', ResetPasswordView.as_view(), name='reset-password'),
    path('resend-otp/', ResendOTPView.as_view(), name='resend-otp'),
    # Profile & Points
    path('profile/', ProfileView.as_view(), name='profile'),
    path('daily-login/', DailyLoginRewardView.as_view(), name='daily-login'),
   
]