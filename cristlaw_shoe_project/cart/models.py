from django.db import models
from products.models import Product


class Cart(models.Model):
    """Model to store shopping cart information."""
    
    session_key = models.CharField(max_length=40, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def _str_(self):
        return f"Cart {self.session_key}"
    
    def get_total_price(self):
        """Calculate total price of all items in cart."""
        total = sum(item.get_item_total() for item in self.items.all())
        return total
    
    def get_item_count(self):
        """Get total number of items in cart."""
        return sum(item.quantity for item in self.items.all())


class CartItem(models.Model):
    """Model to store individual items in a cart."""
    
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='items')
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    added_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        unique_together = ('cart', 'product')
    
    def _str_(self):
        return f"{self.quantity} x {self.product.name}"
    
    def get_item_total(self):
        """Get total price for this item (quantity * price)."""
        return self.quantity * self.product.price
