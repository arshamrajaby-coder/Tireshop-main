from django.urls import path
from .views import orders_views


urlpatterns = [
    path('orders_views/', orders_views, name='orders'),
]