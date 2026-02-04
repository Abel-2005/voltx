"""
URL configuration for shop project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from main.views import *
from userapps import views as user_views
from django.contrib.auth.views import LogoutView
from admins.views import *
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home'),
    path('about',about,name='about'),
    path('contact',contact,name='contact'),
    path('collections',collection,name='collection'),
    
    path('register',register,name='register'),
    path('add_user',user_views.add_user,name='add_user'),
    path('otp_login',user_views.otp_login,name='otp_login'),
    path('login',user_views.login_view,name='login'),
    path('my_orders',user_views.my_orders,name='my_orders'),
    path('logout',LogoutView.as_view(next_page='home'),name='logout'),
    path('admin_login',admin_login,name='admin_login'),
    path('admin_dashboard',admin_dashboard,name='admin_dashboard'),
    path('admin_logout',admin_logout,name='admin_logout'),
    path('admin_view_users',admin_view_users,name='admin_view_users'),
    path('admin_add_product',admin_add_product,name='admin_add_product'),
    path('admin_view_products',admin_view_products,name='admin_view_products'),
    path('profile', user_views.profile, name='profile'),
    path('otp_login', user_views.otp_login, name='otp_login'),
    path('verify_otp', user_views.verify_otp, name='verify_otp'),
   path('buy_now/<int:product_id>/', user_views.buy_now, name='buy_now'),
    path('admin_view_orders', admin_view_orders, name='admin_view_orders'),


    
    

]
urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
