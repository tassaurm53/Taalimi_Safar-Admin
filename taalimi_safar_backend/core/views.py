from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from .models import AboutUs
from .serializers import AboutUsSerializer, FeedbackSerializer

class AboutUsView(APIView):
    permission_classes = [permissions.AllowAny] # Anyone can read About Us

    def get(self, request):
        about = AboutUs.objects.first() 
        if about:
            serializer = AboutUsSerializer(about)
            return Response(serializer.data)
        return Response({"description": "Welcome to Taalimi Safar!"})

class SubmitFeedbackView(APIView):
    permission_classes = [permissions.IsAuthenticated] # Must be logged in

    def post(self, request):
        serializer = FeedbackSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user) 
            return Response({"message": "Thank you for your feedback!"}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)