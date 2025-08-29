# markets/views.py

from django.views.generic import ListView, DetailView
from .models import Market

class MarketListView(ListView):
    model = Market
    template_name = 'markets/market_list.html'
    context_object_name = 'markets'
    paginate_by = 10

class MarketDetailView(DetailView):
    model = Market
    template_name = 'markets/market_detail.html'
    context_object_name = 'market'




