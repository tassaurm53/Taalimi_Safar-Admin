from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from .models import User, OTP

class VerifyOTPView(APIView):
    def post(self, request):
        email = request.data.get('email')
        submitted_otp = request.data.get('otp')
        
        otp_record = OTP.objects.filter(email=email, is_used=False).last()

        if otp_record and not otp_record.is_expired():
          
            if otp_record.otp == submitted_otp:
                
               
                try:
                    user = User.objects.get(email=email)
                    user.is_verified = True
                    user.is_active = True  
                    user.save()
                    
                   
                    otp_record.is_used = True
                    otp_record.save()
                    
                
                    refresh = RefreshToken.for_user(user)
                    
                    return Response({
                        'access': str(refresh.access_token),
                        'refresh': str(refresh),
                        'message': 'OTP Verified successfully!'
                    }, status=status.HTTP_200_OK)
               
                
                except User.DoesNotExist:
                    return Response({'error': 'User not found'}, status=status.HTTP_404_NOT_FOUND)
            else:
                return Response({'error': 'Invalid OTP'}, status=status.HTTP_400_BAD_REQUEST)
        else:
            return Response({'error': 'OTP expired or not found'}, status=status.HTTP_400_BAD_REQUEST)