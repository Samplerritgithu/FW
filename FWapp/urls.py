"""
URL Configuration for FWapp

Organized by module functionality:
- Core: Homepage, static pages
- Catalog: Products, categories
- Accounts: User management (Future)
- Cart: Shopping cart (Future)
"""

from django.urls import path
from . import views

# Namespace for the app
app_name = 'FWapp'

urlpatterns = [
    # ========================================================================
    # CORE URLS - Homepage & Static Pages
    # ========================================================================
    path('', views.homepage, name='home'),
    path('about/', views.about_page, name='about'),
    path('contact/', views.contact_page, name='contact'),
    
    # ========================================================================
    # CATALOG URLS - Products & Categories
    # ========================================================================
    # Product listing and detail pages
    # IMPORTANT: More specific routes must come before generic slug routes
    path('products/', views.ProductListView.as_view(), name='product_list'),
    path('products/add/', views.product_create, name='product_create'),
    path('products/<slug:slug>/edit/', views.product_edit, name='product_edit'),
    path('products/<slug:slug>/delete/', views.product_delete, name='product_delete'),
    path('products/<slug:slug>/json/', views.product_detail_json, name='product_detail_json'),
    path('products/<slug:slug>/', views.ProductDetailView.as_view(), name='product_detail'),
    
    # Category pages
    # IMPORTANT: More specific routes must come before generic slug routes
    path('category/create-ajax/', views.category_create_ajax, name='category_create_ajax'),
    path('category/<slug:slug>/', views.CategoryListView.as_view(), name='category_products'),
    
    # ========================================================================
    # ACCOUNTS URLS - User Management (Future Implementation)
    # ========================================================================
    # TODO: Implement authentication views in Phase 2
    # path('accounts/login/', auth_views.LoginView.as_view(), name='login'),
    # path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),
    # path('accounts/register/', views.register_view, name='register'),
    path('accounts/profile/', views.user_profile, name='profile'),
    # path('accounts/orders/', views.user_orders, name='orders'),

    path('orders/', views.orders_redirect, name='orders'),   # 👈 main entry

    path('orders/place/', views.place_order, name='place_order'),
    path('my-orders/', views.user_orders, name='user_orders'),
    path('seller/orders/', views.seller_orders, name='seller_orders'),



    #category realted urls----------------


    
    # ========================================================================
    # CART URLS - Shopping Cart (Future Implementation)
    # ========================================================================
    # TODO: Implement cart functionality in Phase 2

    path('cart/', views.cart_view, name='cart'),
    path('cart/add/<slug:slug>/', views.add_to_cart, name='add_cart'),
    path('cart/remove/<int:item_id>/', views.remove_from_cart, name='remove_cart_item'),
    path('payment/', views.payment_view, name='payment'),
    path('payment/create-order/', views.create_razorpay_order, name='create_razorpay_order'),
    path('payment/success/', views.razorpay_payment_success, name='razorpay_payment_success'),
    path('payment/failure/', views.razorpay_payment_failure, name='razorpay_payment_failure'),


    path('wishlist/', views.wishlist_view, name='wishlist'),
    path('wishlist/add/<slug:slug>/', views.add_to_wishlist, name='add_wishlist'),
    path('wishlist/remove/<int:item_id>/', views.remove_from_wishlist, name='remove_wishlist'),  
    path('checkout/', views.checkout_view, name='checkout'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    
    # ========================================================================
    # WHATSAPP CHAT URLS
    # ========================================================================
    path('whatsapp/send-message/', views.whatsapp_send_message, name='whatsapp_send_message'),
    path('whatsapp/webhook/', views.whatsapp_webhook, name='whatsapp_webhook'),
    path('whatsapp/chat-history/', views.whatsapp_chat_history, name='whatsapp_chat_history'),
    path('whatsapp/check-messages/', views.whatsapp_check_messages, name='whatsapp_check_messages'),


]

