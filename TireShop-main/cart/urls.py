from django.urls import path
from . import views
from .views import CartTempView


urlpatterns = [
    path('cart_list/', views.cart_list, name='cart_list'),
    path('add/<int:product_id>/', views.cart_add, name='cart_add'),
    path('remove/<int:product_id>/<str:action>', views.cart_remove, name='cart_remove'),
    path('update/<int:product_id>/', views.cart_update_quantity, name='cart_update_quantity'),
    path("cart/", CartTempView.as_view(), name='cart'),
]