# users/forms.py

from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User
from shops.models import ShopCategory


class CustomerRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, label='Email manzil')
    phone = forms.CharField(required=True, label='Telefon raqami')

    class Meta:
        model = User
        fields = ('username', 'email', 'phone', 'password1', 'password2')


class ShopOwnerRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, label='Email manzil')
    phone = forms.CharField(required=True, label='Telefon raqami')
    shop_category = forms.ModelChoiceField(
        queryset=ShopCategory.objects.none(),
        label="Do‘kon toifasi",
        required=True
    )

    class Meta:
        model = User
        fields = ('username', 'email', 'phone', 'password1', 'password2', 'shop_category')

    def __init__(self, *args, **kwargs):
        shop_category_queryset = kwargs.pop('shop_category_queryset', None)
        super().__init__(*args, **kwargs)

        if shop_category_queryset is not None:
            self.fields['shop_category'].queryset = shop_category_queryset








