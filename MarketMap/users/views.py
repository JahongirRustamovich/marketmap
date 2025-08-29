# users/views.py

from django.urls import reverse_lazy
from django.views.generic.edit import FormView
from django.contrib.auth.views import LoginView, LogoutView
from django.shortcuts import render, redirect

from .forms import CustomerRegisterForm, ShopOwnerRegisterForm
from shops.models import ShopCategory
from django.contrib.auth import login

class CustomerRegisterView(FormView):
    template_name = 'users/register_customer.html'
    form_class = CustomerRegisterForm
    success_url = reverse_lazy('users:login')

    def form_valid(self, form):
        user = form.save(commit=False)
        user.is_customer = True
        user.save()
        return super().form_valid(form)


class ShopOwnerRegisterView(FormView):
    template_name = 'users/register_shop_owner.html'
    form_class = ShopOwnerRegisterForm
    success_url = reverse_lazy('users:login')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['shop_category_queryset'] = ShopCategory.objects.all()
        return kwargs

    def form_valid(self, form):
        user = form.save(commit=False)
        user.is_shop_owner = True
        user.save()
        login(self.request, user)  # Avtomatik kirish
        return super().form_valid(form)


class UserLoginView(LoginView):
    template_name = 'users/login.html'


class UserLogoutView(LogoutView):
    next_page = reverse_lazy('home')


def profile_view(request):
    if not request.user.is_authenticated:
        return redirect('users:login')
    return render(request, 'users/profile.html')


def choose_role_view(request):
    return render(request, 'users/choose_role.html')





