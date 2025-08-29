# products/forms.py

from django import forms
from .models import Product

class ProductCreateForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['shop', 'name', 'description', 'price', 'discount_percent', 'image', 'quantity']

    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)
        if user:
            # Faqat foydalanuvchiga tegishli do‘konlarni tanlash mumkin bo‘lsin
            self.fields['shop'].queryset = user.shops.all()



