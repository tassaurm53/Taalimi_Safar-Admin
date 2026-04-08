from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import status
from django.utils import timezone

# Team's Auth Imports
from accounts.utils import get_tokens
from accounts.models import User, OTP
from accounts.tasks import send_otp_email_task
from accounts.rate_limit import check_limit

# App Imports
from user.models import UserProfile, DailyLoginTracker, PointTransaction
from api.serializers import SignupSerializer, UserProfileSerializer

# ==========================================
# AUTHENTICATION VIEWS
# ==========================================

class SignupView(APIView):
    def post(self, request):
        email = request.data.get('email')
        username_input = request.data.get('username')
        password = request.data.get('password')

        # 1. Validation: Ensure no fields are empty
        if not email or not username_input or not password:
            return Response(
                {"error": "Please fill out all fields (username, email, and password)."}, 
                status=status.HTTP_400_BAD_REQUEST
            )

        # 2. Check if username is taken by SOMEONE ELSE (Fixes IntegrityError)
        username_owner = User.objects.filter(username=username_input).first()
        if username_owner and username_owner.email != email:
            return Response(
                {"error": "This username is already taken by another user."}, 
                status=status.HTTP_400_BAD_REQUEST
            )

        # 3. Check if email already exists
        user = User.objects.filter(email=email).first()

        if user:
            if user.is_verified:
                return Response({"error": "Email already registered. Please login."}, status=status.HTTP_400_BAD_REQUEST)
            
            # If user exists but unverified, update their details and resend OTP
            user.username = username_input
            user.set_password(password)
            user.save()
            
            # Sync the profile custom_username
            profile, _ = UserProfile.objects.get_or_create(user=user)
            profile.custom_username = username_input
            profile.save()

            otp_obj = OTP.create_otp(email, 'signup')
            send_otp_email_task.delay(email, otp_obj.otp)
            return Response({"message": "User exists but unverified. New OTP sent!"}, status=status.HTTP_200_OK)

        # 4. Create Brand New User
        serializer = SignupSerializer(data=request.data)
        if serializer.is_valid():
            if not check_limit(email):
                return Response({"error": "Too many requests"}, status=status.HTTP_429_TOO_MANY_REQUESTS)

            user = User.objects.create_user(
                email=email,
                username=username_input,
                password=serializer.validated_data['password']
            )
            user.is_active = False
            user.save()

            # Update profile custom_username (Profile is auto-created by signals)
            profile, _ = UserProfile.objects.get_or_create(user=user)
            profile.custom_username = username_input
            profile.save()

            # Generate & send OTP
            try:
                otp_obj = OTP.create_otp(email, 'signup')
                send_otp_email_task.delay(email, otp_obj.otp)
                return Response({"message": "OTP sent successfully", "username": username_input}, status=status.HTTP_201_CREATED)
            except Exception as e:
                # Cleanup user if email fails to send
                user.delete()
                return Response({"error": f"Failed to send OTP: {str(e)}"}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ResendOTPView(APIView):
    def post(self, request):
        email = request.data.get('email')
        if not email:
            return Response({"error": "Email is required"}, status=status.HTTP_400_BAD_REQUEST)
        
        user = User.objects.filter(email=email).first()
        if not user:
            return Response({"error": "No user found with this email."}, status=status.HTTP_404_NOT_FOUND)

        otp_obj = OTP.create_otp(email, 'signup')
        send_otp_email_task.delay(email, otp_obj.otp)
        
        return Response({"message": "New OTP sent to your email."})


class VerifyOTPView(APIView):
    def post(self, request):
        email = request.data.get('email')
        otp = request.data.get('otp')
        otp_obj = OTP.objects.filter(email=email, is_used=False).last()
        
        if not otp_obj or otp_obj.is_expired():
            return Response({"error": "Invalid or expired OTP"}, status=status.HTTP_400_BAD_REQUEST)
        if otp_obj.otp != otp:
            return Response({"error": "Wrong OTP"}, status=status.HTTP_400_BAD_REQUEST)
            
        otp_obj.is_used = True
        otp_obj.save()
        
        user = User.objects.get(email=email)
        user.is_verified = True
        user.is_active = True
        user.save()
        
        tokens = get_tokens(user)
        return Response({
            "message": "OTP verified",
            "access": tokens["access"],
            "refresh": tokens["refresh"]
        })


class LoginView(APIView):
    def post(self, request):
        user = authenticate(
            email=request.data.get('email'),
            password=request.data.get('password')
        )
        if user:
            tokens = get_tokens(user)
            return Response(tokens)
        return Response({"error": "Invalid credentials"}, status=status.HTTP_401_UNAUTHORIZED)


class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            token = RefreshToken(request.data["refresh"])
            token.blacklist()
            return Response({"message": "Logged out"})
        except:
            return Response({"error": "Invalid token"}, status=status.HTTP_400_BAD_REQUEST)


class ForgotPasswordView(APIView):
    def post(self, request):
        email = request.data.get('email')
        otp_obj = OTP.create_otp(email, 'reset')
        send_otp_email_task.delay(email, otp_obj.otp)
        return Response({"message": "OTP sent"})


class ResetPasswordView(APIView):
    def post(self, request):
        email = request.data.get('email')
        otp = request.data.get('otp')
        new_password = request.data.get('new_password')
        
        otp_obj = OTP.objects.filter(email=email, is_used=False).last()
        if not otp_obj or otp_obj.otp != otp:
            return Response({"error": "Invalid OTP"}, status=status.HTTP_400_BAD_REQUEST)
            
        user = User.objects.get(email=email)
        user.set_password(new_password)
        user.save()
        
        otp_obj.is_used = True
        otp_obj.save()
        return Response({"message": "Password updated"})

# ==========================================
# PROFILE & GAMIFICATION VIEWS
# ==========================================
class ProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        profile, _ = UserProfile.objects.get_or_create(user=request.user)
        serializer = UserProfileSerializer(profile)
        return Response(serializer.data)

    def put(self, request):
        profile, _ = UserProfile.objects.get_or_create(user=request.user)
        serializer = UserProfileSerializer(profile, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            # 🔥 THE FIX: Return only the serializer.data so Android can read it!
            return Response(serializer.data) 
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request):
        profile, _ = UserProfile.objects.get_or_create(user=request.user)
        serializer = UserProfileSerializer(profile, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            # 🔥 THE FIX: Return only the serializer.data so Android can read it!
            return Response(serializer.data) 
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
class DailyLoginRewardView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        today = timezone.now().date()
        tracker, created = DailyLoginTracker.objects.get_or_create(user=request.user)
        
        awarded = False
        if created or tracker.last_login_date < today:
            PointTransaction.objects.create(
                user=request.user,
                amount=10,
                action_type=PointTransaction.ActionType.DAILY_LOGIN,
                description="Daily Login Bonus"
            )
            tracker.last_login_date = today
            tracker.save()
            awarded = True
            
        profile = UserProfile.objects.get(user=request.user)
        
        return Response({
            "points_awarded": awarded,
            "reward_amount": 10 if awarded else 0,
            "total_points": profile.total_points
        })