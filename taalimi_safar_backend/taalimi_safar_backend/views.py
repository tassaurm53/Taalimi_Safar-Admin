from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    return HttpResponse("<h1>Welcome to Taalimi Safar</h1><p>The backend is running!</p>")


