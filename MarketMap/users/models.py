# users/models.py

from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    phone = models.CharField(max_length=20, blank=True, null=True)
    is_customer = models.BooleanField(default=False)
    is_shop_owner = models.BooleanField(default=False)
    is_courier = models.BooleanField(default=False)
    is_approved = models.BooleanField(default=False)









