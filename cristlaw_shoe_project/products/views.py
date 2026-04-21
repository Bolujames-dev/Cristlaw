from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import Product

def shop(request):
    """Display all products in shop"""
    products_list = Product.objects.all().order_by('-created_at')
    
    # Pagination
    paginator = Paginator(products_list, 6)  # 6 products per page
    page_number = request.GET.get('page')
    products = paginator.get_page(page_number)
    
    context = {
        'products': products,
        'paginator': paginator,
    }
    
    return render(request, 'products/shop.html', context)

def product_detail(request, product_id):
    """Display single product details"""
    product = get_object_or_404(Product, id=product_id)
    
    # Get related products (same category or random)
    related_products = Product.objects.exclude(id=product_id)[:3]
    
    context = {
        'product': product,
        'related_products': related_products,
    }
    
    return render(request, 'products/product_detail.html', context)

def search_products(request):
    """Search products by name"""
    query = request.GET.get('q', '').strip()
    products_list = []
    
    if query:
        products_list = Product.objects.filter(name__icontains=query).order_by('-created_at')
    
    # Pagination
    paginator = Paginator(products_list, 12)
    page_number = request.GET.get('page')
    products = paginator.get_page(page_number)
    
    context = {
        'products': products,
        'query': query,
        'paginator': paginator,
    }
    
    return render(request, 'products/search_results.html', context)
