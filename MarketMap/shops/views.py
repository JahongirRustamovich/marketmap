# shops/views.py

from django.views.generic.edit import CreateView
from django.urls import reverse_lazy
from .models import Shop
from .forms import ShopCreateForm

class ShopCreateView(CreateView):
    model = Shop
    form_class = ShopCreateForm
    template_name = 'shops/create_shop.html'
    success_url = reverse_lazy('users:profile')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)




