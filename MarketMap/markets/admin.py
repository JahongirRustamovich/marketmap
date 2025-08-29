
from django.contrib import admin
from .models import Market

@admin.register(Market)
class MarketAdmin(admin.ModelAdmin):
    list_display = ('name', 'address', 'latitude', 'longitude', 'created_at')
    search_fields = ('name', 'address')
    list_filter = ('created_at',)




