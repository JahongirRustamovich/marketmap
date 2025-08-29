# users/mixins.py

from django.shortcuts import redirect
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin

class RoleRequiredMixin(LoginRequiredMixin):
    def dispatch(self, request, *args, **kwargs):
        user = request.user
        if not request.user.is_authenticated:
            messages.warning(request, "Iltimos, tizimga kiring.")
            return redirect('users:login')

        if not (user.is_customer or user.is_shop_owner or user.is_courier):
            messages.warning(request, "Iltimos, rolingizni tanlang.")
            return redirect('users:choose-role')

        return super().dispatch(request, *args, **kwargs)

class ShopOwnerRequiredMixin(RoleRequiredMixin):
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated:
            messages.warning(request, "Iltimos, tizimga kiring.")
            return redirect('users:login')

        if not request.user.is_shop_owner:
            messages.error(request, "Sizda ushbu sahifaga kirish uchun ruxsat yo‘q.")
            return redirect('home')

        return super().dispatch(request, *args, **kwargs)



