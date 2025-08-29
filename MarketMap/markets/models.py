# markets/models.py

from django.db import models

class Market(models.Model):
    name = models.CharField(max_length=255, verbose_name="Bozor nomi")
    description = models.TextField(blank=True, null=True, verbose_name="Bozor tavsifi")
    address = models.CharField(max_length=500, blank=True, null=True, verbose_name="Manzil")
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Bozor"
        verbose_name_plural = "Bozorlar"
        ordering = ['name']

    def __str__(self):
        return self.name




