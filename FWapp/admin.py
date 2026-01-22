"""
Django Admin Configuration for Furniture Ecommerce Platform

Registers all models with enhanced admin interfaces:
- Inline editing for related objects
- List filters and search
- Custom actions
- Optimized queries
"""

from django.contrib import admin
from .models import (
    Category, Product, ProductImage,
    UserProfile, Address, Wishlist,
    Cart, CartItem,
    Order, OrderItem,
    Payment
)


# ============================================================================
# CATALOG MODULE - Admin Configuration
# ============================================================================

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    """Admin interface for product categories"""
    list_display = ['name', 'parent', 'is_active', 'created_at']
    list_filter = ['is_active', 'parent', 'created_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['is_active']
    ordering = ['name']


class ProductImageInline(admin.TabularInline):
    """Inline admin for product images"""
    model = ProductImage
    extra = 1
    fields = ['image', 'alt_text', 'is_primary', 'order']


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    """Admin interface for products with inline images"""
    list_display = [
        'name', 'sku', 'category', 'price', 
        'stock_quantity', 'is_in_stock', 'is_featured', 
        'is_active', 'created_at'
    ]
    list_filter = [
        'is_active', 'is_featured', 'is_in_stock', 
        'category', 'created_at'
    ]
    search_fields = ['name', 'sku', 'description']
    prepopulated_fields = {'slug': ('name',)}
    list_editable = ['is_active', 'is_featured', 'is_in_stock', 'price']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'sku', 'category')
        }),
        ('Description', {
            'fields': ('short_description', 'description')
        }),
        ('Pricing', {
            'fields': ('price', 'compare_price', 'cost_price')
        }),
        ('Inventory', {
            'fields': ('stock_quantity', 'is_in_stock')
        }),
        ('Specifications', {
            'fields': ('specifications',),
            'classes': ('collapse',)
        }),
        ('SEO & Marketing', {
            'fields': ('meta_title', 'meta_description', 'is_featured'),
            'classes': ('collapse',)
        }),
        ('Status', {
            'fields': ('is_active', 'created_at', 'updated_at')
        }),
    )
    
    inlines = [ProductImageInline]
    
    def get_queryset(self, request):
        """Optimize query with select_related"""
        return super().get_queryset(request).select_related('category')


@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    """Admin interface for product images"""
    list_display = ['product', 'is_primary', 'order', 'created_at']
    list_filter = ['is_primary', 'created_at']
    search_fields = ['product__name', 'alt_text']
    list_editable = ['is_primary', 'order']


# ============================================================================
# ACCOUNTS MODULE - Admin Configuration
# ============================================================================

@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    """Admin interface for user profiles"""
    list_display = ['user', 'phone', 'newsletter_subscribed', 'created_at']
    list_filter = ['newsletter_subscribed', 'created_at']
    search_fields = ['user__username', 'user__email', 'phone']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    """Admin interface for user addresses"""
    list_display = [
        'user', 'full_name', 'city', 'state', 
        'address_type', 'is_default'
    ]
    list_filter = ['address_type', 'is_default', 'state', 'created_at']
    search_fields = ['user__username', 'full_name', 'city', 'pincode']
    list_editable = ['is_default']


@admin.register(Wishlist)
class WishlistAdmin(admin.ModelAdmin):
    """Admin interface for user wishlist"""
    list_display = ['user', 'product', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'product__name']
    
    def get_queryset(self, request):
        """Optimize query with select_related"""
        return super().get_queryset(request).select_related('user', 'product')


# ============================================================================
# CART MODULE - Admin Configuration (Future)
# ============================================================================

class CartItemInline(admin.TabularInline):
    """Inline admin for cart items"""
    model = CartItem
    extra = 0
    fields = ['product', 'quantity']


@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    """Admin interface for shopping carts"""
    list_display = ['id', 'user', 'session_key', 'created_at', 'updated_at']
    list_filter = ['created_at', 'updated_at']
    search_fields = ['user__username', 'session_key']
    readonly_fields = ['created_at', 'updated_at']
    inlines = [CartItemInline]


# ============================================================================
# ORDERS MODULE - Admin Configuration (Future)
# ============================================================================

class OrderItemInline(admin.TabularInline):
    """Inline admin for order items"""
    model = OrderItem
    extra = 0
    readonly_fields = ['product', 'quantity', 'price']


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    """Admin interface for orders"""
    list_display = [
        'order_number', 'user', 'status', 
        'total', 'created_at'
    ]
    list_filter = ['status', 'created_at']
    search_fields = ['order_number', 'user__username', 'user__email']
    readonly_fields = ['order_number', 'created_at', 'updated_at']
    list_editable = ['status']
    
    fieldsets = (
        ('Order Information', {
            'fields': ('order_number', 'user', 'status')
        }),
        ('Pricing', {
            'fields': ('subtotal', 'shipping_cost', 'tax', 'total')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at')
        }),
    )
    
    inlines = [OrderItemInline]
    
    def get_queryset(self, request):
        """Optimize query with select_related"""
        return super().get_queryset(request).select_related('user')


# ============================================================================
# PAYMENTS MODULE - Admin Configuration (Future)
# ============================================================================

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    """Admin interface for payments"""
    list_display = [
        'transaction_id', 'order', 'payment_method', 
        'status', 'amount', 'created_at'
    ]
    list_filter = ['status', 'payment_method', 'created_at']
    search_fields = ['transaction_id', 'order__order_number']
    readonly_fields = ['created_at', 'updated_at']
    list_editable = ['status']
    
    def get_queryset(self, request):
        """Optimize query with select_related"""
        return super().get_queryset(request).select_related('order', 'order__user')


# ============================================================================
# Admin Site Customization
# ============================================================================

# Customize admin site header and title
admin.site.site_header = "FW - Furniture Store Admin"
admin.site.site_title = "FW Admin Portal"
admin.site.index_title = "Welcome to FW Admin Dashboard"
