# products/views.py

from django.views.generic.edit import CreateView
from django.urls import reverse_lazy
from .forms import ProductCreateForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView
from django.db.models import Q
from .models import Product, Shop
from django.views.generic import ListView
from .models import Product
from shops.models import Shop


class ProductCreateView(LoginRequiredMixin, CreateView):
    model = Product
    form_class = ProductCreateForm
    template_name = 'products/create_product.html'
    success_url = reverse_lazy('users:profile')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['user'] = self.request.user  # formda user ni uzatamiz
        return kwargs

    def form_valid(self, form):
        return super().form_valid(form)


class ProductListView(ListView):
    model = Product
    template_name = 'products/product_list.html'
    context_object_name = 'products'
    paginate_by = 10

    def get_queryset(self):
        queryset = Product.objects.select_related('shop').all()
        q = self.request.GET.get('q')
        shop_id = self.request.GET.get('shop')
        min_price = self.request.GET.get('min_price')
        max_price = self.request.GET.get('max_price')

        if q:
            queryset = queryset.filter(name__icontains=q)
        if shop_id:
            queryset = queryset.filter(shop_id=shop_id)
        if min_price:
            queryset = queryset.filter(price__gte=min_price)
        if max_price:
            queryset = queryset.filter(price__lte=max_price)

        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['shops'] = Shop.objects.all()
        context['current_shop'] = self.request.GET.get('shop', '')
        context['current_min_price'] = self.request.GET.get('min_price', '')
        context['current_max_price'] = self.request.GET.get('max_price', '')
        context['current_search'] = self.request.GET.get('q', '')
        return context












