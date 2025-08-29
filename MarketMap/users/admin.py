# users/admin.py

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('id', 'username', 'email', 'phone', 'is_customer', 'is_shop_owner', 'is_courier', 'is_approved')
    list_filter = ('is_customer', 'is_shop_owner', 'is_courier', 'is_approved')
    list_editable = ('is_approved',)




