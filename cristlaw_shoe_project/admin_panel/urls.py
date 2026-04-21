from django.urls import path
from . import views

app_name = 'admin_panel'

urlpatterns = [
    # Authentication
    path('login/', views.admin_login, name='login'),
    path('logout/', views.admin_logout, name='logout'),
    
    # Dashboard
    path('dashboard/', views.admin_dashboard, name='dashboard'),
    
    # Product Management
    path('products/add/', views.add_product, name='add_product'),
    path('products/<int:product_id>/edit/', views.edit_product, name='edit_product'),
    path('products/<int:product_id>/delete/', views.delete_product, name='delete_product'),
    
    # Analytics
    path('sales/', views.sales_analytics, name='sales'),
    
    # Settings
    path('settings/', views.admin_settings, name='settings'),
    path('settings/password/', views.change_password, name='change_password'),
]
