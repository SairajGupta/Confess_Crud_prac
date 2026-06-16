from django.shortcuts import render

# Create your views here.
def login(request):
    return render(request, 'login.html')  # Ensure this file exists in Home/templates/
