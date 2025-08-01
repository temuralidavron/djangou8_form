from django.shortcuts import render, redirect

from car.forms import  CarForms
from car.models import Car


# Create your views here.


def get_car(request):
    cars=Car.objects.all()
    return render(request,"car/list.html",{'cars':cars})


def create_car(request):
    if request.method=='POST':
        form=CarForms(request.POST)
        if form.is_valid():
            form.save()
            return redirect("list-car")
    else:
        form=CarForms()
    return render(request,"car/create.html",{'form':form})