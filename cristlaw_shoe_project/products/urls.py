from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    path('shop/', views.shop, name='shop'),
    path('<int:product_id>/', views.product_detail, name='product_detail'),
    path('search/', views.search_products, name='search'),
]
