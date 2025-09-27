from django.db import models
from products.models import Tire
from accounts.models import CustomUser


class Cart(models.Model):
    product = models.ForeignKey(Tire, on_delete=models.CASCADE, related_name='cart_items')
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='cart_items')
    quantity = models.PositiveSmallIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('user', 'product')

    def __str__(self):
        return f'{self.user} : {self.product} ({self.quantity})'