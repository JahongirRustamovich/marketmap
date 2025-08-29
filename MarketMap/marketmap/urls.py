# marketmap/urls.py

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TemplateView.as_view(template_name='home.html'), name='home'),

    # App URL-lari
    path('users/', include('users.urls', namespace='users')),
    path('markets/', include('markets.urls', namespace='markets')),
    path('shops/', include('shops.urls', namespace='shops')),
    path('products/', include('products.urls', namespace='products')),
]

# Static va media fayllar (faqat DEBUG rejimida)
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)


