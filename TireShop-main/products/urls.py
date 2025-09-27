from django.urls import path
from .views import TireListView, IndexView, FavoriteListView, RemoveFromFavoriteView, AddToFavoriteView, ProductTempView, FavoriteTempView

app_name = "products"

urlpatterns = [
    path('tires/', TireListView.as_view(), name='tire_list'),
    path('', IndexView.as_view(), name='index'),
    path('favorites/', FavoriteListView.as_view(), name='favorites'),
    path('favorites/add/<int:tire_id>/', AddToFavoriteView.as_view(), name='add_to_favorites'),
    path('favorites/remove/<int:tire_id>/', RemoveFromFavoriteView.as_view(), name='remove_from_favorites'),
    path("products/", ProductTempView.as_view(), name='products'),
    path("favorite/", FavoriteTempView.as_view(), name='favorites'),
]