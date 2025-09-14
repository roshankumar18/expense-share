from django.db import models

from django.contrib.auth.models import AbstractUser
# Create your models here.

class CustomUser(AbstractUser):
    CURRENCY_CHOICES = [
        ('USD', 'US Dollar'),
        ('EUR', 'Euro'),
        ('INR', 'Indian Rupee'),
        ('GBP', 'British Pound'),
    ]

    phone_number = models.CharField(max_length = 20, )
    currency = models.CharField(max_length=3, choices=CURRENCY_CHOICES, default='USD')


