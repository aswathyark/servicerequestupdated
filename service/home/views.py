from django.http import HttpResponse
from django.shortcuts import render,redirect

from .forms import BookingForm
from .models import section,staff,booking

# Create your views here.
def home(request):
    return render(request,"index.html")
def service(request):
    sec={
        'sec':section.objects.all()
    }
    return render(request,"service.html",sec)

def staff_s(request):
    dict_sta={
        'sta':staff.objects.all()
    }
    return render(request,"staff.html",dict_sta)
def book_ing(request):
    if request.method=="POST":
        form=BookingForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('confirmation.html')
    form=BookingForm()
    dict_form={
        'form':form
    }
    return render(request,"booking.html",dict_form)
def confirmation(request):
    return render(request,'confirmation.html')