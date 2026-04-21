from django.contrib import admin
from .models import Cart, CartItem


class CartItemInline(admin.TabularInline):
    """Inline admin for CartItems within Cart."""
    model = CartItem
    extra = 0
    readonly_fields = ('added_at',)


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    """Admin interface for managing shopping carts."""
    
    list_display = ('session_key', 'get_item_count', 'get_total_price', 'created_at')
    list_filter = ('created_at', 'updated_at')
    search_fields = ('session_key',)
    readonly_fields = ('session_key', 'created_at', 'updated_at')
    inlines = [CartItemInline]
    
    def get_item_count(self, obj):
        return obj.get_item_count()
    get_item_count.short_description = 'Items'
    
    def get_total_price(self, obj):
        return f"₦{obj.get_total_price()}"
    get_total_price.short_description = 'Total Price'


@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    """Admin interface for managing cart items."""
    
    list_display = ('product', 'quantity', 'get_item_total', 'added_at')
    list_filter = ('added_at',)
    search_fields = ('product__name',)
    readonly_fields = ('added_at',)
    
    def get_item_total(self, obj):
        return f"₦{obj.get_item_total()}"
    get_item_total.short_description = 'Total'
