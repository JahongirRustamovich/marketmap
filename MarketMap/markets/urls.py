# markets/urls.py

from django.urls import path
from .views import MarketListView, MarketDetailView

app_name = 'markets'

urlpatterns = [
    path('', MarketListView.as_view(), name='market-list'),
    path('<int:pk>/', MarketDetailView.as_view(), name='market-detail'),
]


