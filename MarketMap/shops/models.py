# shops/models.py

from django.db import models
from django.conf import settings
from markets.models import Market


class ShopCategory(models.Model):
    name = models.CharField(max_length=255, verbose_name="Do‘kon toifasi")

    def __str__(self):
        return self.name


class Shop(models.Model):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='shops',
        verbose_name="Do‘kon egasi"
    )
    market = models.ForeignKey(
        Market,
        on_delete=models.CASCADE,
        related_name='shops',
        verbose_name="Bozor"
    )
    category = models.ForeignKey(
        ShopCategory,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        verbose_name="Do‘kon toifasi"
    )
    name = models.CharField(max_length=255, verbose_name="Do‘kon nomi")
    # address = models.CharField(max_length=500, blank=True, null=True, verbose_name="Manzil")
    phone = models.CharField(max_length=20, blank=True, null=True, verbose_name="Telefon raqam")

    row_number = models.PositiveIntegerField(verbose_name="Qator raqami")
    # block_number = models.PositiveIntegerField(verbose_name="Blok")
    block = models.CharField(max_length=5, verbose_name="Blok")  # <-- bu o‘zgartirilgan
    shop_number = models.PositiveIntegerField(verbose_name="Do‘kon raqami")

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Do‘kon"
        verbose_name_plural = "Do‘konlar"
        ordering = ['market', 'row_number', 'block', 'shop_number']

    def __str__(self):
        return f"{self.market.name} - Q{self.row_number} B{self.block} R{self.shop_number} - {self.name}"






