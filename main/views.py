from django.shortcuts import render
from admins.models import Product

# Create your views here.

def home(request):
    featured_products = Product.objects.order_by('-created_at')[:3]
    return render(request, "home.html", {
        "featured_products": featured_products
    })

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')

def collection(request):
    products = Product.objects.all()
    return render(request, "collection.html", {"products": products})

def login(request):
    return render(request,'login.html')

def register(request):
    return render(request,'register.html')
