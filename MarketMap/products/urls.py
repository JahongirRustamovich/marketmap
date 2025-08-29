# products/urls.py

from django.urls import path
from .views import ProductCreateView, ProductListView

app_name = 'products'  # <-- bu juda muhim

urlpatterns = [
    path('create/', ProductCreateView.as_view(), name='create-product'),
    path('', ProductListView.as_view(), name='product-list'),
]



