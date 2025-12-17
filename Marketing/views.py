from django.shortcuts import render,redirect
from .models import Contact

# Create your views here.
def index(request):
    if request.method=='POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        subject=request.POST.get('subject')
        message=request.POST.get('message')
        query=Contact(name=name,email=email,subject=subject,message=message)
        query.save()
        return redirect("/")
    return render(request, 'index.html')
def portfolio(request):
    return render(request, 'portfolio-details.html')
def services(request):
    return render(request, 'service-details.html')
def start(request):
    return render(request, 'starter-page.html')
