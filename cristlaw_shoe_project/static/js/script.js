// Cristlaw Shoe - Main JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Product quantity validation
    const quantityInputs = document.querySelectorAll('input[name="quantity"]');
    quantityInputs.forEach(input => {
        input.addEventListener('change', function() {
            if (this.value < 1) {
                this.value = 1;
            }
            if (this.value > this.max) {
                this.value = this.max;
            }
        });
    });

    // Auto-hide alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });

    // Add smooth scroll behavior
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function(e) {
            e.preventDefault();
            const target = document.querySelector(this.getAttribute('href'));
            if (target) {
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // Format currency values
    const priceElements = document.querySelectorAll('[data-price]');
    priceElements.forEach(element => {
        const price = parseFloat(element.getAttribute('data-price'));
        element.textContent = '₦' + price.toLocaleString('en-NG', {
            minimumFractionDigits: 2,
            maximumFractionDigits: 2
        });
    });
});

// Format currency function
function formatCurrency(value) {
    return '₦' + parseFloat(value).toLocaleString('en-NG', {
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    });
}

// Update cart count
function updateCartCount(count) {
    const cartBadge = document.querySelector('.navbar-nav .badge');
    if (cartBadge) {
        if (count > 0) {
            cartBadge.textContent = count;
            cartBadge.style.display = 'inline-block';
        } else {
            cartBadge.style.display = 'none';
        }
    }
}

// Add to cart with AJAX (Optional enhancement)
function addToCartAjax(productId, quantity = 1) {
    const formData = new FormData();
    formData.append('quantity', quantity);
    formData.append('csrfmiddlewaretoken', document.querySelector('[name=csrfmiddlewaretoken]').value);

    fetch(/cart/add/${productId}/, {
        method: 'POST',
        body: formData
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            showNotification('Product added to cart!', 'success');
            updateCartCount(data.cart_count);
        } else {
            showNotification(data.message, 'error');
        }
    })
    .catch(error => console.error('Error:', error));
}

// Show notification toast
function showNotification(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = alert alert-${type} alert-dismissible fade show;
    alertDiv.setAttribute('role', 'alert');
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;

    const container = document.querySelector('main') || document.body;
    container.insertBefore(alertDiv, container.firstChild);

    setTimeout(() => {
        const bsAlert = new bootstrap.Alert(alertDiv);
        bsAlert.close();
    }, 5000);
}

// Search validation
const searchForm = document.querySelector('form[action*="search"]');
if (searchForm) {
    searchForm.addEventListener('submit', function(e) {
        const input = this.querySelector('input[name="q"]');
        if (input.value.trim().length < 2) {
            e.preventDefault();
            showNotification('Please enter at least 2 characters to search', 'warning');
        }
    });
}

// Quantity counter for cart
const quantityButtons = document.querySelectorAll('[data-quantity-btn]');
quantityButtons.forEach(button => {
    button.addEventListener('click', function() {
        const input = this.parentElement.querySelector('input[name="quantity"]');
        const action = this.getAttribute('data-quantity-btn');
        let value = parseInt(input.value);

        if (action === 'increase') {
            if (value < parseInt(input.max)) {
                value++;
            }
        } else if (action === 'decrease') {
            if (value > 1) {
                value--;
            }
        }

        input.value = value;
    });
});

// Product image zoom effect
const productImages = document.querySelectorAll('.product-card img, .card-img-top');
productImages.forEach(img => {
    img.addEventListener('mouseenter', function() {
        this.style.transform = 'scale(1.1)';
    });

    img.addEventListener('mouseleave', function() {
        this.style.transform = 'scale(1)';
    });
});

// Form validation
const forms = document.querySelectorAll('form[novalidate]');
forms.forEach(form => {
    form.addEventListener('submit', function(e) {
        if (!this.checkValidity()) {
            e.preventDefault();
            e.stopPropagation();
        }
        this.classList.add('was-validated');
    });
});

// Log page load
console.log('Cristlaw Shoe E-Commerce Platform Loaded Successfully');