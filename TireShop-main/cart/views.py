from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Cart
from products.models import Tire
from django.shortcuts import render
from django.views.generic import TemplateView

class CartTempView(TemplateView):
    template_name = "cart.html"


@login_required
def cart_add(request, product_id):
    product = get_object_or_404(Tire, id=product_id)
    cart_item, created = Cart.objects.get_or_create(
        user=request.user,
        product=product,
        defaults={'quantity': 1}
    )
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    return redirect('cart_list')

@login_required
def cart_remove(request, product_id):
    cart_item = get_object_or_404(Cart, user=request.user, product_id=product_id)
    cart_item.delete()
    return redirect('cart_list')

@login_required
def cart_update_quantity(request, product_id, action):
    cart_item = get_object_or_404(Cart, user=request.user, product_id=product_id)
    if action == "increase":
        cart_item.quantity += 1
    elif action == "decrease" and cart_item.quantity > 1:
        cart_item.quantity -= 1
    cart_item.save()
    return redirect('cart_list')

@login_required
def cart_list(request):
    cart_items = Cart.objects.filter(user=request.user)
    total_price = sum(item.product.price * item.quantity for item in cart_items)
    return render(request, 'cart/cart_list.html', {
        'cart_items': cart_items,
        'all_price': total_price
    })