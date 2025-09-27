from django.shortcuts import render
from .models import Oder


def orders_views (request) :
    orders = Oder.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'cart.html', {
        'orders' : orders
    })