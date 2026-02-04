
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test,login_required
from django.contrib.auth.models import User
from .models import Product
from userapps.models import Order

def is_admin(user):
    return user.is_authenticated and user.is_staff

def admin_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user and user.is_staff:
            login(request, user)
            return redirect("admin_dashboard")
        else:
            messages.error(request, "Invalid admin credentials")

    return render(request, "admin_login.html")


@user_passes_test(is_admin)
def admin_dashboard(request):
    return render(request, "admin_dashboard.html")


def admin_logout(request):
    logout(request)
    return redirect("admin_login")


@login_required(login_url="admin_login")
def admin_view_users(request):
    if not request.user.is_staff:
        return redirect("login")

    users = User.objects.all().select_related("profile")
    return render(request, "admin_view_users.html", {"users": users})

@login_required(login_url="admin_login")
def admin_add_product(request):
    if not request.user.is_staff:
        return redirect("login")

    if request.method == "POST":
        name = request.POST.get("name")
        price = request.POST.get("price")
        description = request.POST.get("description")
        stock = request.POST.get("stock")
        image = request.FILES.get("image")

        Product.objects.create(
            name=name,
            price=price,
            description=description,
            stock=stock,
            image=image
        )

        return redirect("admin_view_products")

    return render(request, "admin_add_product.html")


@login_required(login_url="admin_login")
def admin_view_products(request):
    if not request.user.is_staff:
        return redirect("login")

    products = Product.objects.all()
    return render(request, "admin_view_products.html", {"products": products})

@user_passes_test(is_admin)
def admin_view_orders(request):
    orders = Order.objects.select_related("user", "product").order_by("-created_at")
    return render(request, "admin_view_orders.html", {
        "orders": orders
    })