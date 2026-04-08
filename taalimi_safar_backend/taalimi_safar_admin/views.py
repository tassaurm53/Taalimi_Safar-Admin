from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello, Django!")



#def dashboard(request):
    #return render(request, "admin/dashboard.html")



#def admin_dashboard(request):
    # This is where you will eventually fetch data from your database
    # For now, we just tell Django which HTML file to "render"
   # return render(request, 'admin/dashboard.html')
def dashboard_view(request):
    return render(request, 'dashboard.html', {
        'total_courses': 15,        # Example data
        'total_scholarships': 5     # Example data
    })