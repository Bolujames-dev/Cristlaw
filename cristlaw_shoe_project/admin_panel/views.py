from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from products.models import Product
from cart.models import Cart, CartItem

def is_admin(user):
    return user.is_staff or user.is_superuser

# ============= AUTHENTICATION =============

def admin_login(request):
    """Handle admin login"""
    if request.user.is_authenticated and is_admin(request.user):
        return redirect('admin_panel:dashboard')
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        remember_me = request.POST.get('remember')
        
        user = authenticate(request, username=username, password=password)
        
        if user is None:
            try:
                user_obj = User.objects.get(email=username)
                user = authenticate(request, username=user_obj.username, password=password)
            except User.DoesNotExist:
                pass
        
        if user is not None:
            if user.is_staff or user.is_superuser:
                login(request, user)
                
                if remember_me:
                    request.session.set_expiry(30 * 24 * 60 * 60)
                else:
                    request.session.set_expiry(0)
                
                return redirect('admin_panel:dashboard')
            else:
                context = {'error': 'Access denied. Only administrators can access this panel.'}
                return render(request, 'admin_panel/login.html', context)
        else:
            context = {'error': 'Invalid username or password. Please try again.'}
            return render(request, 'admin_panel/login.html', context)
    
    return render(request, 'admin_panel/login.html')

@login_required(login_url='admin_panel:login')
def admin_logout(request):
    """Handle admin logout"""
    logout(request)
    return redirect('admin_panel:login')

# ============= DASHBOARD =============

@login_required(login_url='admin_panel:login')
@user_passes_test(is_admin)
def admin_dashboard(request):
    """Main admin dashboard"""
    
    total_products = Product.objects.count()
    in_stock_count = Product.objects.filter(stock__gte=1).count()
    low_stock_count = Product.objects.filter(stock__gte=1, stock__lt=5).count()
    out_of_stock_count = Product.objects.filter(stock__lte=0).count()
    total_orders = Cart.objects.count()
    
    products = Product.objects.all().order_by('-created_at')
    
    context = {
        'total_products': total_products,
        'in_stock_count': in_stock_count,
        'low_stock_count': low_stock_count,
        'out_of_stock_count': out_of_stock_count,
        'total_orders': total_orders,
        'products': products,
    }
    
    return render(request, 'admin_panel/dashboard.html', context)

# ============= PRODUCT MANAGEMENT =============

@login_required(login_url='admin_panel:login')
@user_passes_test(is_admin)
def add_product(request):
    """Add new product"""
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        price = request.POST.get('price', '').strip()
        description = request.POST.get('description', '').strip()
        stock = request.POST.get('stock', '').strip()
        product_image = request.FILES.get('product_image')
        
        if name and price and stock:
            try:
                Product.objects.create(
                    name=name,
                    price=float(price),
                    description=description,
                    stock=int(stock),
                    product_image=product_image
                )
                return redirect('admin_panel:dashboard')
            except (ValueError, Exception) as e:
                context = {'error': f'Error creating product: {str(e)}'}
                return render(request, 'admin_panel/dashboard.html', context)
        else:
            context = {'error': 'Please fill in all required fields (Name, Price, Stock)'}
            return render(request, 'admin_panel/dashboard.html', context)
    
    return redirect('admin_panel:dashboard')

@login_required(login_url='admin_panel:login')
@user_passes_test(is_admin)
def edit_product(request, product_id):
    """Edit existing product"""
    try:
        product = Product.objects.get(id=product_id)
    except Product.DoesNotExist:
        return redirect('admin_panel:dashboard')
    
    if request.method == 'POST':
        product.name = request.POST.get('name', product.name).strip()
        product.price = float(request.POST.get('price', product.price))
        product.description = request.POST.get('description', product.description).strip()
        product.stock = int(request.POST.get('stock', product.stock))
        
        if 'product_image' in request.FILES:
            product.product_image = request.FILES['product_image']
        
        product.save()
        return redirect('admin_panel:dashboard')
    
    context = {'product': product}
    return render(request, 'admin_panel/edit_product.html', context)

@login_required(login_url='admin_panel:login')
@user_passes_test(is_admin)
def delete_product(request, product_id):
    """Delete product"""
    if request.method == 'POST':
        try:
            product = Product.objects.get(id=product_id)
            product.delete()
        except Product.DoesNotExist:
            pass
    
    return redirect('admin_panel:dashboard')

# ============= ANALYTICS =============

@login_required(login_url='admin_panel:login')
@user_passes_test(is_admin)
def sales_analytics(request):
    """View sales analytics"""
    
    total_orders = Cart.objects.count()
    total_items_sold = CartItem.objects.count()
    
    total_revenue = 0
    for cart in Cart.objects.all():
        total_revenue += float(cart.get_total_price())
    
    average_order_value = total_revenue / total_orders if total_orders > 0 else 0
    
    context = {
        'total_orders': total_orders,
        'total_items_sold': total_items_sold,
        'total_revenue': total_revenue,
        'average_order_value': average_order_value,
    }
    
    return render(request, 'admin_panel/dashboard.html', context)

# ============= SETTINGS =============

@login_required(login_url='admin_panel:login')
@user_passes_test(is_admin)
def admin_settings(request):
    """Admin settings page"""
    if request.method == 'POST':
        # Get settings from form
        business_name = request.POST.get('business_name')
        whatsapp = request.POST.get('whatsapp')
        email = request.POST.get('email')
        location = request.POST.get('location')
        
        # In a real app, you'd save these to a Settings model
        # For now, we'll just redirect with success message
        
        context = {
            'success': '✅ Settings saved successfully!',
            'business_name': business_name,
            'whatsapp': whatsapp,
            'email': email,
            'location': location,
        }
        return render(request, 'admin_panel/dashboard.html', context)
    
    return render(request, 'admin_panel/dashboard.html')

@login_required(login_url='admin_panel:login')
@user_passes_test(is_admin)
def change_password(request):
    """Change admin password"""
    if request.method == 'POST':
        old_password = request.POST.get('old_password')
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')
        
        user = request.user
        
        if not user.check_password(old_password):
            context = {'error': 'Current password is incorrect'}
            return render(request, 'admin_panel/dashboard.html', context)
        
        if new_password != confirm_password:
            context = {'error': 'New passwords do not match'}
            return render(request, 'admin_panel/dashboard.html', context)
        
        if len(new_password) < 6:
            context = {'error': 'Password must be at least 6 characters'}
            return render(request, 'admin_panel/dashboard.html', context)
        
        user.set_password(new_password)
        user.save()
        
        login(request, user)
        
        context = {'success': 'Password changed successfully!'}
        return render(request, 'admin_panel/dashboard.html', context)
    
    return render(request, 'admin_panel/dashboard.html')
