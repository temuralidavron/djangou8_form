from lib2to3.fixes.fix_input import context

from django.shortcuts import render, redirect
from django.template.context_processors import request

from .models import Product


# Create your views here.


def get_product(request):
    products=Product.objects.all()
    context={
        'products':products
    }
    return render(request,'product/list.html',context)

def create_product(request):
    if request.method=='POST':
        title=request.POST.get('title')
        price=request.POST.get('price')
        description=request.POST.get('description')
        quantity=request.POST.get("quantity")
        Product.objects.create(
            title=title,
            price=price,
            description=description,
            quantity=quantity
        )
        return redirect("list")

    return render(request,"product/create.html")


def detail_product(request,pk):
    product=Product.objects.get(pk=pk)
    context={
        "product":product
    }
    return render(request,'product/detail.html',context)

def update_product(request,pk):
    product=Product.objects.get(pk=pk)
    if request.method=='POST':
        title=request.POST.get('title',product.title)
        price=request.POST.get('price',product.price)
        description=request.POST.get('description',product.description)
        quantity=request.POST.get('quantity',product.quantity)
        product.title=title
        product.price=price
        product.description=description
        product.quantity=quantity
        product.save()
        return redirect("list")
    return render(request,'product/update.html',{'product':product})



def delete_product(request,pk):
    product=Product.objects.get(pk=pk)
    if request.method=='POST':
        product.delete()
        return redirect("list")
    return render(request,"product/delete.html",{"product":product})