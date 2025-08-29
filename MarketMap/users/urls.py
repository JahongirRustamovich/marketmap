# users/urls.py

from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    path('register-customer/', views.CustomerRegisterView.as_view(), name='register-customer'),
    path('register-shop-owner/', views.ShopOwnerRegisterView.as_view(), name='register-shop-owner'),
    path('login/', views.UserLoginView.as_view(), name='login'),
    path('logout/', views.UserLogoutView.as_view(), name='logout'),
    path('profile/', views.profile_view, name='profile'),
    path('choose-role/', views.choose_role_view, name='choose-role'),
]







