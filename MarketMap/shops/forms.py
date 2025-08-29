# shops/forms.py

from django import forms
from .models import Shop, ShopCategory, Market

class ShopCreateForm(forms.ModelForm):
    class Meta:
        model = Shop
        fields = ['market', 'row_number', 'block', 'shop_number', 'name', 'category', 'phone']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['market'].queryset = Market.objects.all()
        self.fields['category'].queryset = ShopCategory.objects.all()








