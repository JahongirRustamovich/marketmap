# products/models.py

from django.db import models
from shops.models import Shop

class Product(models.Model):
    shop = models.ForeignKey(
        Shop,
        on_delete=models.CASCADE,
        related_name='products',
        verbose_name="Do‘kon"
    )
    name = models.CharField(max_length=255, verbose_name="Mahsulot nomi")
    description = models.TextField(blank=True, null=True, verbose_name="Tavsif")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Narxi")
    discount_percent = models.PositiveIntegerField(default=0, verbose_name="Chegirma (%)", help_text="0 dan 100 gacha bo‘lgan foiz")
    image = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="Mahsulot rasmi")
    quantity = models.PositiveIntegerField(default=1, verbose_name="Miqdori")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Mahsulot"
        verbose_name_plural = "Mahsulotlar"
        ordering = ['shop', 'name']

    def __str__(self):
        return f"{self.name} ({self.shop.name})"

    def get_discounted_price(self):
        if self.discount_percent > 0:
            discount_amount = (self.price * self.discount_percent) / 100
            return self.price - discount_amount
        return self.price





