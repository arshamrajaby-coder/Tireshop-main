from django.db import models
from accounts.models import CustomUser
from products.models import Tire


class Oder(models.Model):
    STATUS_CHOICES = [
        ("pending", "در انتظار پرداخت"),
        ("paid", "پرداخت شده"),
        ("shipped", "ارسال شده"),
        ("delivered", "تحویل داده شده"),
        ("cancelled", "لغو شده"),
    ]

    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, related_name='orders')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending")
    phone = models.CharField(max_length=15)
    first_name = models.CharField(max_length=250)
    last_name = models.CharField(max_length=250)
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    def __str__(self):
        return f'Order #{self.id} - {self.first_name} {self.last_name}'


class OrderItem(models.Model):
    order = models.ForeignKey(Oder, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Tire, on_delete=models.CASCADE, related_name='order_items')
    quantity = models.PositiveSmallIntegerField()

    def __str__(self):
        return f'{self.product} x {self.quantity}'