# from django.shortcuts import render
# from Plants.models import Plant
# Create your views here.
from django.http import HttpResponse
from django.shortcuts import render,get_object_or_404

from .models import Plant

def Home(request):
    return render(request,'Home/index.html')


def Gallery(request):
    
    plants = Plant.objects.all()
    print(plants)  # Will show in PowerShell
    return render(request, 'Gallery/index.html', {'data': plants})

def Aboutus(request):
    return render(request,'Aboutus/index.html')
def Contactus(request):
    return render(request,'Contactus/index.html')
def Detail(request,id):
    plant_detail=get_object_or_404(Plant,pk=id)
    return render(request,'Detail/index.html',{'detail':plant_detail})
def AddToCart(request,id):
    plant_detail=get_object_or_404(Plant,pk=id)
    # price=price+plant_detail.price
    return render(request,'AddToCart/index.html',{'detail':plant_detail})

