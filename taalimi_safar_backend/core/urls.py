from django.urls import path
from .views import AboutUsView, SubmitFeedbackView

urlpatterns = [
    # ... any existing paths you have ...
    path('about/', AboutUsView.as_view(), name='about-us'),
    path('feedback/', SubmitFeedbackView.as_view(), name='submit-feedback'),
]