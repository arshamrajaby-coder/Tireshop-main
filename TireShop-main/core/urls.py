from django.urls import path
from .views import IndexView, BrandView, WeblogView

urlpatterns = [
    path("", IndexView.as_view(), name='index'),
    path("brand/", BrandView.as_view(), name='brand'),
    path("weblog/", WeblogView.as_view(), name='weblog'),
]