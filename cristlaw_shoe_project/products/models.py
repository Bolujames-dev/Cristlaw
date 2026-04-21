from django.db import models


class Product(models.Model):
    """Model for shoe products in the Cristlaw Shoe store."""
    
    name = models.CharField(max_length=255, unique=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField()
    product_image = models.ImageField(upload_to='products/')
    stock = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Product'
        verbose_name_plural = 'Products'
    
    def _str_(self):
        return self.name
    
    def is_in_stock(self):
        return self.stock > 0
