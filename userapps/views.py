from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth.models import User
from django.core.mail import send_mail
from .models import Profile
from shop import settings
import random
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404
from .models import Order
from admins.models import Product

def generate_otp():
    otp=""
    for i in range(6):
        otp += str(random.randint(0, 9))
    return otp

def register(request):
    return render(request, "register.html")


def add_user(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        profile_pic = request.FILES.get("profile_pic")

        # basic validation
        if not username or not email or not password:
            messages.error(request, "All fields are required")
            return redirect("register")

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
            return redirect("register")

        
        user=User.objects.create_user(
            username=username,
            email=email,
            password=password,
            
        )
        profile = user.profile   # already exists (created by signal)
        profile.profile_pic = profile_pic
        profile.save()


        send_mail(
            'Welcome to Voltx',
            f'Hi {username}, thank you for registering at Voltx!',
            settings.EMAIL_HOST_USER,
            [email],
            fail_silently=False,
        )

       
        messages.success(request, "Registration successful. Please login.")
        return redirect("login")

    return render(request, "register.html")

def otp_login(request):
    return render(request, "otp_login.html")

def login_view(request):
    if request.method == "POST":
        print("POST DATA:", request.POST)

        username = request.POST.get("username")
        password = request.POST.get("password")

        print("USERNAME:", username)
        print("PASSWORD:", password)

        user = authenticate(request, username=username, password=password)
        print("AUTH RESULT:", user)

        if user is not None:
            auth_login(request, user)
            print("LOGIN SUCCESS")
            return redirect("home")
        else:
            print("LOGIN FAILED")
            messages.error(request, "Invalid username or password")

    return render(request, "login.html")

@login_required
def my_orders(request):
    return render(request, "my_orders.html")

@login_required
def profile(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    return render(request, "profile.html", {"profile": profile})

def otp_login(request):
    if request.method == "POST":
        email = request.POST.get("email")

        user = User.objects.filter(email=email).first()
        if not user:
            messages.error(request, "Email not registered")
            return redirect("otp_login")

        otp = generate_otp()
        request.session["otp"] = otp
        request.session["otp_user_id"] = user.id

        send_mail(
            "VoltX OTP Login",
            f"Your OTP is {otp}",
            settings.EMAIL_HOST_USER,
            [email],
            fail_silently=False,
        )

        # 🔥 THIS LINE WAS MISSING
        return redirect("verify_otp")

    return render(request, "otp_login.html")


    return redirect("otp_login")

def verify_otp(request):
    if request.method == "POST":
        entered_otp = request.POST.get("otp")

        session_otp = request.session.get("otp")
        
        user_id = request.session.get("otp_user_id")

        print("SESSION OTP:", request.session.get("otp"))
        print("SESSION USER ID:", request.session.get("otp_user_id"))

        # 🔒 HARD SAFETY CHECK
        if not session_otp or not user_id:
            messages.error(request, "OTP session expired. Please try again.")
            return redirect("otp_login")

        if entered_otp != session_otp:
            messages.error(request, "Invalid OTP")
            return redirect("verify_otp")

        try:
            user = User.objects.get(id=user_id)
        except User.DoesNotExist:
            messages.error(request, "User no longer exists.")
            return redirect("otp_login")

        auth_login(request, user)

        # cleanup
        request.session.pop("otp", None)
        request.session.pop("otp_user_id", None)

        return redirect("home")

    return render(request, "verify_otp.html")

@login_required
def buy_now(request, product_id):
    product = get_object_or_404(Product, id=product_id)

    Order.objects.create(
        user=request.user,
        product=product,
        price=product.price
    )

    messages.success(request, "Order placed successfully!")
    return redirect("my_orders")

@login_required
def my_orders(request):
    orders = Order.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "my_orders.html", {"orders": orders})
