

from django.shortcuts import render, get_object_or_404, redirect
from django.views.generic import ListView, DetailView
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.utils.text import slugify
from django.db import models
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from .models import Product, Category, ProductImage
from .forms import ProductForm, CategoryForm
from django.contrib.auth import authenticate, login as auth_login
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth.hashers import make_password
from django.db import IntegrityError
from .models import *



def homepage(request):
    """
    Main homepage view
    Displays:
    - Featured products
    - Popular categories
    - Hero banner
    """
    # Get featured products for homepage
    featured_products = Product.objects.filter(
        is_active=True,
        is_featured=True,
        is_in_stock=True
    )[:8]
    
    # Get main categories (top-level only)
    main_categories = Category.objects.filter(
        parent=None,
        is_active=True
    )[:6]
    
    context = {
        'featured_products': featured_products,
        'main_categories': main_categories,
        'page_title': 'Home - Premium Furniture Store',
    }
    
    return render(request, 'home.html', context)


def about_page(request):
    """
    About Us page
    TODO: Implement content in Phase 2
    """
    context = {
        'page_title': 'About Us - Premium Furniture Store',
    }
    return render(request, 'about.html', context)


def contact_page(request):
    """
    Contact Us page
    TODO: Implement contact form in Phase 2
    """
    context = {
        'page_title': 'Contact Us - Premium Furniture Store',
    }
    return render(request, 'contact.html', context)



class ProductListView(ListView):
    """
    Product listing page with filtering and sorting
    URL: /products/
    """
    model = Product
    template_name = 'product_list.html'
    context_object_name = 'products'
    paginate_by = 12

    def get_queryset(self):
        queryset = Product.objects.filter(
            is_active=True,
            is_in_stock=True
        ).select_related('category')

        category_slug = self.request.GET.get('category')
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)

        min_price = self.request.GET.get('min_price')
        max_price = self.request.GET.get('max_price')

        if min_price:
            queryset = queryset.filter(price__gte=min_price)
        if max_price:
            queryset = queryset.filter(price__lte=max_price)

        sort_by = self.request.GET.get('sort', '-created_at')
        return queryset.order_by(sort_by)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context['categories'] = Category.objects.filter(is_active=True)
        context['page_title'] = 'All Products - Premium Furniture Store'

        context['is_seller'] = False
        context['is_customer'] = False

        if self.request.user.is_authenticated:
            try:
                role = self.request.user.profile.role

                context['is_seller'] = (
                    role == 'seller'
                    or self.request.user.is_staff
                    or self.request.user.is_superuser
                )
                context['is_customer'] = role == 'customer'

            except Exception:
                context['is_seller'] = self.request.user.is_staff or self.request.user.is_superuser
                context['is_customer'] = not context['is_seller']

        return context


class ProductDetailView(DetailView):
    """
    Individual product detail page
    URL: /products/<slug>/
    """
    model = Product
    template_name = 'product.html'
    context_object_name = 'product'
    slug_field = 'slug'
    
    def get_queryset(self):
        return Product.objects.filter(is_active=True).select_related('category')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        product = self.get_object()
        
        # Get related products from same category
        context['related_products'] = Product.objects.filter(
            category=product.category,
            is_active=True,
            is_in_stock=True
        ).exclude(id=product.id)[:4]
        
        # Check if user is seller for showing Edit/Delete buttons
        context['is_seller'] = False
        if self.request.user.is_authenticated:
            try:
                context['is_seller'] = self.request.user.profile.role == 'seller' or self.request.user.is_staff or self.request.user.is_superuser
            except:
                context['is_seller'] = self.request.user.is_staff or self.request.user.is_superuser
        
        context['page_title'] = f"{product.name} - Premium Furniture Store"
        
        return context


@require_http_methods(["GET"])
def product_detail_json(request, slug):
    """
    JSON endpoint for product quick-view modal on product list page.
    """
    product = get_object_or_404(
        Product.objects.select_related("category").prefetch_related("images"),
        slug=slug,
        is_active=True,
    )

    first_image = product.images.first()

    return JsonResponse(
        {
            "id": product.id,
            "slug": product.slug,
            "name": product.name,
            "sku": product.sku,
            "category": product.category.name if product.category_id else "",
            "price": str(product.price),
            "compare_price": str(product.compare_price) if product.compare_price else None,
            "discount_percentage": product.discount_percentage,
            "short_description": product.short_description or "",
            "description": product.description or "",
            "stock_quantity": product.stock_quantity,
            "is_in_stock": product.is_in_stock,
            "image": first_image.image.url if first_image else None,
        }
    )

class CategoryListView(ListView):
    model = Product
    template_name = 'category_products.html'
    context_object_name = 'products'
    paginate_by = 12
    
    def get_queryset(self):
        self.category = get_object_or_404(
            Category,
            slug=self.kwargs['slug'],
            is_active=True
        )
        return Product.objects.filter(
            category=self.category,
            is_active=True,
            is_in_stock=True
        ).order_by('-created_at')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['category'] = self.category
        context['page_title'] = f"{self.category.name} - Premium Furniture Store"
        return context




def user_profile(request):
    """
    User profile page
    TODO: Implement in Phase 2
    """
    # Placeholder for user profile
    context = {
        'page_title': 'My Profile',
    }
    return render(request, 'profile.html', context)





# ============================================================================
# CART MODULE - Shopping Cart (Future Implementation)
# ============================================================================

def cart_view(request):
    """
    Shopping cart page
    TODO: Implement in Phase 2
    """
    context = {
        'page_title': 'Shopping Cart',
    }
    return render(request, 'cart.html', context)


from django.contrib.auth.decorators import login_required
from .models import Cart, CartItem

@login_required(login_url='FWapp:login')
def checkout_view(request):
    # Get user's cart
    cart = Cart.objects.filter(user=request.user).first()

    # Handle empty cart safely
    if not cart:
        cart_items = []
        total_price = 0
    else:
        cart_items = CartItem.objects.filter(cart=cart).select_related('product')
        total_price = sum(
            item.product.price * item.quantity
            for item in cart_items
        )

    context = {
        'items': cart_items,
        'total_price': total_price,
        'page_title': 'Checkout',
    }
    return render(request, 'checkout.html', context)





def register(request):
    if request.method == 'POST':
        full_name = request.POST.get('full_name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        role = request.POST.get('role', 'customer')  # ✅ NEW
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        # Basic validation
        if not all([full_name, email, phone, password, confirm_password, role]):
            return render(request, 'register.html', {
                'error': 'All fields are required'
            })

        if password != confirm_password:
            return render(request, 'register.html', {
                'error': 'Passwords do not match'
            })

        try:
            # Create User
            user = User.objects.create(
                username=email,
                email=email,
                password=make_password(password),
                first_name=full_name
            )

            # Create UserProfile with role
            UserProfile.objects.create(
                user=user,
                phone=phone,
                role=role
            )

            return redirect('FWapp:login')

        except IntegrityError:
            return render(request, 'register.html', {
                'error': 'Email already registered'
            })

    return render(request, 'register.html')



def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password')

        if not email or not password:
            return render(request, 'login.html', {
                'error': 'Email and password are required'
            })

        try:
            user = User.objects.get(username=email)
        except User.DoesNotExist:
            return render(request, 'login.html', {
                'error': 'Invalid email or password'
            })

        user = authenticate(request, username=user.username, password=password)

        if user is None:
            return render(request, 'login.html', {
                'error': 'Invalid email or password'
            })

        auth_login(request, user)
        return redirect('FWapp:home')  # change to your landing page

    return render(request, 'login.html')


# ============================================================================
# ADMIN MODULE - Product Management
# ============================================================================

def is_seller(user):
    """Check if user is a seller"""
    if not user.is_authenticated:
        return False
    # Check if user has profile with seller role, or is staff/superuser
    try:
        return user.profile.role == 'seller' or user.is_staff or user.is_superuser
    except:
        return user.is_staff or user.is_superuser


@login_required
@user_passes_test(is_seller, login_url='FWapp:login')
@require_http_methods(["GET", "POST"])
def category_create_ajax(request):
    """
    Create a new category via AJAX
    Returns JSON response
    """
    if request.method == 'POST':
        try:
            # Create a mutable copy of POST data
            post_data = request.POST.copy()
            
            # Handle is_active checkbox - if not present or 'false', set to False
            if 'is_active' not in post_data or post_data.get('is_active') == 'false':
                post_data['is_active'] = False
            else:
                post_data['is_active'] = True
            
            # Handle parent field - convert empty string to None
            if 'parent' in post_data and not post_data['parent']:
                post_data['parent'] = None
            
            form = CategoryForm(post_data, request.FILES)
            if form.is_valid():
                category = form.save()
                return JsonResponse({
                    'success': True,
                    'message': f'Category "{category.name}" created successfully!',
                    'category': {
                        'id': category.id,
                        'name': category.name,
                        'slug': category.slug
                    }
                })
            else:
                # Convert form errors to a more readable format
                errors_dict = {}
                for field, error_list in form.errors.items():
                    errors_dict[field] = [str(error) for error in error_list]
                
                return JsonResponse({
                    'success': False,
                    'errors': errors_dict
                }, status=400)
        except Exception as e:
            return JsonResponse({
                'success': False,
                'errors': {'__all__': [f'An error occurred: {str(e)}']}
            }, status=500)
    
    return JsonResponse({'success': False, 'errors': {'__all__': ['Invalid request method']}}, status=400)


@login_required
@user_passes_test(is_seller, login_url='FWapp:login')
def product_create(request):
    """
    Create a new product
    Only accessible to staff/admin users
    """
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        
        if form.is_valid():
            # Create product
            product = form.save(commit=False)
            
            # Generate slug if not provided
            if not product.slug:
                product.slug = slugify(product.name)
            
            # Ensure unique slug
            base_slug = product.slug
            counter = 1
            while Product.objects.filter(slug=product.slug).exists():
                product.slug = f"{base_slug}-{counter}"
                counter += 1
            
            product.save()
            
            # Handle multiple image uploads
            images = request.FILES.getlist('images')
            if images:
                for idx, image in enumerate(images):
                    ProductImage.objects.create(
                        product=product,
                        image=image,
                        is_primary=(idx == 0),  # First image is primary
                        order=idx
                    )
            else:
                # If no images uploaded, create a placeholder
                # You can handle this differently if needed
                pass
            
            messages.success(request, f'Product "{product.name}" created successfully!')
            return redirect('FWapp:product_list')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = ProductForm()
    
    context = {
        'form': form,
        'page_title': 'Add New Product - Seller',
        'action': 'create',
    }
    return render(request, 'product.html', context)


from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.utils.text import slugify
from django.db import models

from .models import Product, ProductImage
from .forms import ProductForm


@login_required
@user_passes_test(is_seller, login_url='FWapp:login')
def product_edit(request, slug):
    """
    Edit an existing product
    Only accessible to sellers
    """
    product = get_object_or_404(Product, slug=slug)

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)

        if form.is_valid():
            product = form.save(commit=False)

            # Regenerate slug if name changed
            old_name = Product.objects.get(pk=product.pk).name
            if not product.slug or product.name != old_name:
                product.slug = slugify(product.name)

                base_slug = product.slug
                counter = 1
                while Product.objects.filter(slug=product.slug).exclude(pk=product.pk).exists():
                    product.slug = f"{base_slug}-{counter}"
                    counter += 1

            product.save()

            # 🔁 REPLACE PRODUCT IMAGES
            new_images = request.FILES.getlist('images')

            if new_images:
                # Delete old images
                product.images.all().delete()

                # Save new images
                for idx, image in enumerate(new_images):
                    ProductImage.objects.create(
                        product=product,
                        image=image,
                        is_primary=(idx == 0),  # first image = primary
                        order=idx
                    )

            messages.success(
                request,
                f'Product "{product.name}" updated successfully!'
            )

            return redirect('FWapp:product_list')

        else:
            messages.error(request, 'Please correct the errors below.')

    else:
        form = ProductForm(instance=product)

    context = {
        'form': form,
        'product': product,
        'page_title': f'Edit {product.name} - Seller',
        'action': 'edit',
    }

    return render(request, 'product.html', context)



@login_required
@user_passes_test(is_seller, login_url='FWapp:login')
def product_delete(request, slug):
    """
    Deactivate a product instead of deleting it
    (Required because Product is protected by OrderItem)
    """

    product = get_object_or_404(Product, slug=slug)

    if request.method == 'POST':
        # 🔒 SAFE DELETE (SOFT DELETE)
        product.is_active = False
        product.save(update_fields=['is_active'])

        messages.success(
            request,
            f'Product "{product.name}" has been deleted successfully.'
        )
        return redirect('FWapp:product_list')

    return render(request, 'product.html', {
        'product': product,
        'action': 'delete',
    })




from django.shortcuts import get_object_or_404, redirect
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.contrib import messages

@login_required
def add_to_cart(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)

    cart, _ = Cart.objects.get_or_create(user=request.user)

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product
    )

    if not created:
        cart_item.quantity += 1
    cart_item.save()

    # AJAX request → return JSON
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        cart_count = CartItem.objects.filter(cart=cart).count()
        return JsonResponse({
            'success': True,
            'cart_count': cart_count
        })

    # Normal request → redirect + message
    messages.success(request, "Product added to cart")
    return redirect(request.META.get('HTTP_REFERER', 'FWapp:product_list'))


@login_required
def add_to_wishlist(request, slug):
    product = get_object_or_404(Product, slug=slug, is_active=True)

    Wishlist.objects.get_or_create(
        user=request.user,
        product=product
    )

    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        wishlist_count = Wishlist.objects.filter(user=request.user).count()
        return JsonResponse({
            'success': True,
            'wishlist_count': wishlist_count
        })

    messages.success(request, "Product added to wishlist")
    return redirect(request.META.get('HTTP_REFERER', 'FWapp:product_list'))

@login_required
def cart_view(request):
    cart = Cart.objects.filter(user=request.user).first()
    items = cart.items.select_related('product') if cart else []

    total_price = sum(
        item.product.price * item.quantity for item in items
    )

    context = {
        'cart': cart,
        'items': items,
        'total_price': total_price,
        'page_title': 'My Cart'
    }
    return render(request, 'cart.html', context)
@login_required
def remove_from_cart(request, item_id):
    item = get_object_or_404(CartItem, id=item_id, cart__user=request.user)
    item.delete()
    messages.success(request, "Item removed from cart")
    return redirect('FWapp:cart')

@login_required
def wishlist_view(request):
    wishlist_items = Wishlist.objects.filter(
        user=request.user
    ).select_related('product')

    context = {
        'wishlist_items': wishlist_items,
        'page_title': 'My Wishlist'
    }
    return render(request, 'wishlist.html', context)
@login_required
def remove_from_wishlist(request, item_id):
    item = get_object_or_404(Wishlist, id=item_id, user=request.user)
    item.delete()
    messages.success(request, "Removed from wishlist")
    return redirect('FWapp:wishlist')




@login_required(login_url='FWapp:login')
def payment_view(request):
    return render(request, 'payments.html')

import uuid
from decimal import Decimal
from django.contrib.auth.decorators import login_required, user_passes_test
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404
from django.views.decorators.http import require_POST

from .models import Order, OrderItem
from .models import CartItem   # assuming existing cart model


# -------------------------
# Helper
# -------------------------
def generate_order_number():
    return f"FW-{uuid.uuid4().hex[:10].upper()}"


# -------------------------
# CUSTOMER: PLACE ORDER
# -------------------------
import uuid
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from .models import Cart, CartItem, Order, OrderItem

@login_required(login_url='FWapp:login')
def place_order(request):
    if request.method != "POST":
        return JsonResponse({"success": False, "message": "Invalid request"}, status=400)

    try:
        cart = Cart.objects.get(user=request.user)
        cart_items = CartItem.objects.filter(cart=cart)

        if not cart_items.exists():
            return JsonResponse({"success": False, "message": "Cart is empty"})

        subtotal = sum(item.product.price * item.quantity for item in cart_items)

        order = Order.objects.create(
            user=request.user,
            order_number=str(uuid.uuid4()).split('-')[0].upper(),
            subtotal=subtotal,
            total=subtotal,
            shipping_cost=0,
            tax=0,
            status='confirmed'
        )

        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.price
            )

        # Clear cart
        cart_items.delete()

        return JsonResponse({"success": True})

    except Cart.DoesNotExist:
        return JsonResponse({"success": False, "message": "Cart not found"}, status=400)

    except Exception as e:
        # IMPORTANT: log this in real apps
        return JsonResponse(
            {"success": False, "message": str(e)},
            status=500
        )


# -------------------------
# CUSTOMER: MY ORDERS
# -------------------------
@login_required
def user_orders(request):
    orders = (
        Order.objects
        .filter(user=request.user)
        .prefetch_related('items__product')
    )

    return render(request, 'orders.html', {
        'orders': orders,
        'page_title': 'My Orders'
    })


# -------------------------
# SELLER CHECK
# -------------------------
def is_seller(user):
    return user.is_staff   # or your custom seller logic


# -------------------------
# SELLER: VIEW ALL ORDERS
# -------------------------
@login_required(login_url='FWapp:login')
def seller_orders(request):
    if not request.user.profile.role == 'seller':
        return redirect('FWapp:login')

    # Get all order items for this seller
    order_items = OrderItem.objects.filter(product__seller=request.user).select_related('order', 'product')

    # Group items by order
    orders = {}
    for item in order_items:
        if item.order.id not in orders:
            orders[item.order.id] = {
                'order_number': item.order.order_number,
                'status': item.order.status,
                'items': []
            }
        orders[item.order.id]['items'].append(item)

    context = {
        'orders': orders.values(),
        'page_title': 'Seller Orders'
    }
    return render(request, 'seller_orders.html', context)

@login_required(login_url='FWapp:login')
def orders_redirect(request):
    if request.user.is_staff:   # or is_seller
        return redirect('FWapp:seller_orders')
    else:
        return redirect('FWapp:user_orders')


# ============================================================================
# WHATSAPP CHAT INTEGRATION
# ============================================================================
import json
import requests
import hmac
import hashlib
from django.conf import settings
from django.views.decorators.csrf import csrf_exempt
from django.utils import timezone
from .models import WhatsAppChat

# WhatsApp Business Cloud API Configuration
WHATSAPP_API_URL = "https://graph.facebook.com/v18.0"


@csrf_exempt
@require_http_methods(["POST"])
def whatsapp_send_message(request):
    """
    Send message to WhatsApp using Business Cloud API
    POST /whatsapp/send-message/
    """
    try:
        data = json.loads(request.body)
        message_text = data.get('message', '').strip()
        session_id = data.get('session_id', '')
        phone_number = data.get('phone_number', WHATSAPP_RECIPIENT_NUMBER)
        
        if not message_text:
            return JsonResponse({
                'success': False,
                'error': 'Message text is required'
            }, status=400)
        
        WHATSAPP_ACCESS_TOKEN = getattr(settings, 'WHATSAPP_ACCESS_TOKEN', '')
        WHATSAPP_PHONE_NUMBER_ID = getattr(settings, 'WHATSAPP_PHONE_NUMBER_ID', '')
        
        if not WHATSAPP_ACCESS_TOKEN or not WHATSAPP_PHONE_NUMBER_ID:
            return JsonResponse({
                'success': False,
                'error': 'WhatsApp API not configured. Please set WHATSAPP_ACCESS_TOKEN and WHATSAPP_PHONE_NUMBER_ID in settings.'
            }, status=500)
        
        # Format phone number (remove + and spaces)
        formatted_phone = phone_number.replace('+', '').replace(' ', '').replace('-', '')
        
        # Send message via WhatsApp Business Cloud API
        url = f"{WHATSAPP_API_URL}/{WHATSAPP_PHONE_NUMBER_ID}/messages"
        headers = {
            'Authorization': f'Bearer {WHATSAPP_ACCESS_TOKEN}',
            'Content-Type': 'application/json'
        }
        payload = {
            "messaging_product": "whatsapp",
            "to": formatted_phone,
            "type": "text",
            "text": {
                "body": message_text
            }
        }
        
        response = requests.post(url, headers=headers, json=payload, timeout=10)
        response_data = response.json()
        
        if response.status_code == 200:
            # Save message to database
            whatsapp_message_id = response_data.get('messages', [{}])[0].get('id', '')
            WhatsAppChat.objects.create(
                session_id=session_id,
                phone_number=phone_number,
                message_type='sent',
                message_text=message_text,
                whatsapp_message_id=whatsapp_message_id
            )
            
            return JsonResponse({
                'success': True,
                'message_id': whatsapp_message_id
            })
        else:
            error_message = response_data.get('error', {}).get('message', 'Unknown error')
            return JsonResponse({
                'success': False,
                'error': f'WhatsApp API error: {error_message}',
                'details': response_data
            }, status=response.status_code)
            
    except json.JSONDecodeError:
        return JsonResponse({
            'success': False,
            'error': 'Invalid JSON data'
        }, status=400)
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=500)


@csrf_exempt
@require_http_methods(["GET", "POST"])
def whatsapp_webhook(request):
    """
    WhatsApp Webhook for receiving messages
    GET: Webhook verification
    POST: Receive incoming messages
    """
    if request.method == 'GET':
        # Webhook verification
        mode = request.GET.get('hub.mode')
        token = request.GET.get('hub.verify_token')
        challenge = request.GET.get('hub.challenge')
        
        WHATSAPP_WEBHOOK_VERIFY_TOKEN = getattr(settings, 'WHATSAPP_WEBHOOK_VERIFY_TOKEN', 'whatsapp_verify_token_123')
        
        if mode == 'subscribe' and token == WHATSAPP_WEBHOOK_VERIFY_TOKEN:
            return JsonResponse({'hub.challenge': challenge}, status=200)
        else:
            return JsonResponse({'error': 'Invalid verification token'}, status=403)
    
    elif request.method == 'POST':
        # Verify webhook signature (optional but recommended)
        signature = request.headers.get('X-Hub-Signature-256', '')
        if signature:
            # Verify signature logic here if needed
            pass
        
        try:
            data = json.loads(request.body)
            entry = data.get('entry', [{}])[0]
            changes = entry.get('changes', [{}])[0]
            value = changes.get('value', {})
            messages = value.get('messages', [])
            
            for message in messages:
                if message.get('type') == 'text':
                    from_number = message.get('from', '')
                    message_id = message.get('id', '')
                    message_text = message.get('text', {}).get('body', '')
                    
                    # Format phone number
                    formatted_phone = f"+{from_number}"
                    
                    # Get or create session ID (you might want to link this to a user)
                    # For now, we'll use phone number as session identifier
                    session_id = f"whatsapp_{from_number}"
                    
                    # Save received message
                    WhatsAppChat.objects.create(
                        session_id=session_id,
                        phone_number=formatted_phone,
                        message_type='received',
                        message_text=message_text,
                        whatsapp_message_id=message_id
                    )
            
            return JsonResponse({'success': True}, status=200)
            
        except Exception as e:
            print(f"Webhook error: {str(e)}")
            return JsonResponse({
                'success': False,
                'error': str(e)
            }, status=500)
    
    return JsonResponse({'error': 'Method not allowed'}, status=405)


@require_http_methods(["GET"])
def whatsapp_chat_history(request):
    """
    Get chat history for a session
    GET /whatsapp/chat-history/?session_id=xxx
    """
    session_id = request.GET.get('session_id', '')
    
    if not session_id:
        return JsonResponse({
            'success': False,
            'error': 'session_id is required'
        }, status=400)
    
    # Get messages for this session
    messages = WhatsAppChat.objects.filter(session_id=session_id).order_by('timestamp')[:50]
    
    message_list = []
    for msg in messages:
        message_list.append({
            'text': msg.message_text,
            'type': msg.message_type,
            'timestamp': msg.timestamp.strftime('%I:%M %p')
        })
    
    return JsonResponse({
        'success': True,
        'messages': message_list
    })


@require_http_methods(["GET"])
def whatsapp_check_messages(request):
    """
    Check for new messages since last check
    GET /whatsapp/check-messages/?session_id=xxx
    """
    session_id = request.GET.get('session_id', '')
    last_check = request.GET.get('last_check', '')
    
    if not session_id:
        return JsonResponse({
            'success': False,
            'error': 'session_id is required'
        }, status=400)
    
    # Get unread messages for this session
    query = WhatsAppChat.objects.filter(
        session_id=session_id,
        message_type='received',
        is_read=False
    ).order_by('timestamp')
    
    if last_check:
        try:
            last_check_time = timezone.datetime.fromisoformat(last_check.replace('Z', '+00:00'))
            query = query.filter(timestamp__gt=last_check_time)
        except:
            pass
    
    messages = list(query[:10])
    
    # Mark as read
    for msg in messages:
        msg.is_read = True
        msg.save()
    
    message_list = []
    for msg in messages:
        message_list.append({
            'text': msg.message_text,
            'type': msg.message_type,
            'timestamp': msg.timestamp.strftime('%I:%M %p')
        })
    
    return JsonResponse({
        'success': True,
        'new_messages': message_list
    })


# ============================================================================
# RAZORPAY PAYMENT INTEGRATION
# ============================================================================
import razorpay
import time
from decimal import Decimal
from django.conf import settings
from .models import Payment

# Initialize Razorpay client
RAZORPAY_KEY_ID = getattr(settings, 'RAZORPAY_KEY_ID', '')
RAZORPAY_KEY_SECRET = getattr(settings, 'RAZORPAY_KEY_SECRET', '')

if RAZORPAY_KEY_ID and RAZORPAY_KEY_SECRET:
    razorpay_client = razorpay.Client(auth=(RAZORPAY_KEY_ID, RAZORPAY_KEY_SECRET))
else:
    razorpay_client = None


@login_required(login_url='FWapp:login')
def create_razorpay_order(request):
    """
    Create Razorpay order and return order details
    POST /payment/create-order/
    """
    if request.method != 'POST':
        return JsonResponse({'success': False, 'error': 'Invalid request method'}, status=400)
    
    if not razorpay_client:
        return JsonResponse({
            'success': False,
            'error': 'Razorpay not configured. Please set RAZORPAY_KEY_ID and RAZORPAY_KEY_SECRET in settings.'
        }, status=500)
    
    try:
        # Get user's cart
        cart = Cart.objects.filter(user=request.user).first()
        if not cart:
            return JsonResponse({'success': False, 'error': 'Cart is empty'}, status=400)
        
        cart_items = CartItem.objects.filter(cart=cart).select_related('product')
        if not cart_items.exists():
            return JsonResponse({'success': False, 'error': 'Cart is empty'}, status=400)
        
        # Calculate total amount
        total_amount = sum(item.product.price * item.quantity for item in cart_items)
        amount_in_paise = int(total_amount * 100)  # Razorpay expects amount in paise
        
        # Create order in Razorpay
        razorpay_order = razorpay_client.order.create({
            'amount': amount_in_paise,
            'currency': 'INR',
            'receipt': f'order_{request.user.id}_{int(time.time())}',
            'notes': {
                'user_id': str(request.user.id),
                'username': request.user.username
            }
        })
        
        return JsonResponse({
            'success': True,
            'order_id': razorpay_order['id'],
            'amount': amount_in_paise,
            'currency': 'INR',
            'key_id': RAZORPAY_KEY_ID
        })
        
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=500)


@login_required(login_url='FWapp:login')
@csrf_exempt
@require_http_methods(["POST"])
def razorpay_payment_success(request):
    """
    Handle successful Razorpay payment
    POST /payment/success/
    """
    try:
        data = json.loads(request.body)
        razorpay_order_id = data.get('razorpay_order_id')
        razorpay_payment_id = data.get('razorpay_payment_id')
        razorpay_signature = data.get('razorpay_signature')
        
        if not all([razorpay_order_id, razorpay_payment_id, razorpay_signature]):
            return JsonResponse({
                'success': False,
                'error': 'Missing payment details'
            }, status=400)
        
        # Verify payment signature
        if razorpay_client:
            params_dict = {
                'razorpay_order_id': razorpay_order_id,
                'razorpay_payment_id': razorpay_payment_id,
                'razorpay_signature': razorpay_signature
            }
            
            try:
                razorpay_client.utility.verify_payment_signature(params_dict)
            except razorpay.errors.SignatureVerificationError:
                return JsonResponse({
                    'success': False,
                    'error': 'Payment signature verification failed'
                }, status=400)
        
        # Get user's cart
        cart = Cart.objects.filter(user=request.user).first()
        if not cart:
            return JsonResponse({'success': False, 'error': 'Cart not found'}, status=400)
        
        cart_items = CartItem.objects.filter(cart=cart).select_related('product')
        if not cart_items.exists():
            return JsonResponse({'success': False, 'error': 'Cart is empty'}, status=400)
        
        # Calculate totals
        subtotal = sum(item.product.price * item.quantity for item in cart_items)
        
        # Create order
        order = Order.objects.create(
            user=request.user,
            order_number=generate_order_number(),
            subtotal=subtotal,
            total=subtotal,
            shipping_cost=0,
            tax=0,
            status='confirmed'
        )
        
        # Create order items
        for item in cart_items:
            OrderItem.objects.create(
                order=order,
                product=item.product,
                quantity=item.quantity,
                price=item.product.price
            )
        
        # Create payment record
        Payment.objects.create(
            order=order,
            transaction_id=razorpay_payment_id,
            payment_method='card',
            status='completed',
            amount=subtotal
        )
        
        # Clear cart
        cart_items.delete()
        
        return JsonResponse({
            'success': True,
            'order_id': order.id,
            'order_number': order.order_number,
            'message': 'Payment successful and order placed!'
        })
        
    except json.JSONDecodeError:
        return JsonResponse({
            'success': False,
            'error': 'Invalid JSON data'
        }, status=400)
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': str(e)
        }, status=500)


@login_required(login_url='FWapp:login')
def razorpay_payment_failure(request):
    """
    Handle failed Razorpay payment
    GET /payment/failure/
    """
    error_message = request.GET.get('error', 'Payment failed. Please try again.')
    
    context = {
        'error_message': error_message,
        'page_title': 'Payment Failed'
    }
    return render(request, 'payment_failure.html', context)
