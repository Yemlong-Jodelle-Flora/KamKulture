from itertools import product
from math import prod
from pyexpat import model
from django.db import models
from store.models import Product
from django.conf import settings

# Create your models here.
class Order(model.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='order_user')
    f_name = models.CharField(max_length=20)
    l_name = models.CharField(max_length=20)
    phone_num = models.IntegerField(max_digits=15)
    total_paid = models.IntegerField(max_digits=9)
    order_key = models.CharField(max_length=200)
    billing_status = models.BooleanField(default=False)
    
    class Meta:
        ordering = ('-created',)
        
    def __str__(self):
        return str(self.created)
    
class OrderItem(models.Model):
    order = models.ForeignKey(Order, related_name='items', on_delete=models.CASCADE)
    product = models.ForeignKey(Product, related_name='order_items', on_delete=models.CASCADE)
    price = models.IntegerField(max_digits=9)
    quantity = models.PositiveIntegerField(default=1)
    
    def __str__(self):
        return str(self.id)