from django.contrib import admin
from .models import Product


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """Admin interface for managing products."""
    
    list_display = ('name', 'price', 'stock', 'is_in_stock', 'created_at')
    list_filter = ('created_at', 'stock')
    search_fields = ('name', 'description')
    readonly_fields = ('created_at',)
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'price', 'description')
        }),
        ('Media', {
            'fields': ('product_image',)
        }),
        ('Inventory', {
            'fields': ('stock',)
        }),
        ('Metadata', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
