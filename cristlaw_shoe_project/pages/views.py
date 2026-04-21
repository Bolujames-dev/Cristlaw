from django.shortcuts import render
from django.core.paginator import Paginator
from products.models import Product

def home(request):
    """Home page with featured products and pagination"""
    # Get all products for featured section
    products_list = Product.objects.all().order_by('-created_at')
    
    # Pagination - 6 products per page
    paginator = Paginator(products_list, 6)
    page_number = request.GET.get('page')
    featured_products = paginator.get_page(page_number)
    
    context = {
        'featured_products': featured_products,
        'page_obj': featured_products,  # For pagination template
        'paginator': paginator,
    }
    return render(request, 'pages/index.html', context)

def about(request):
    """About page"""
    return render(request, 'pages/about.html')

def contact(request):
    """Contact page"""
    return render(request, 'pages/contact.html')

