from .models import Cart, CartItem, Wishlist

def cart_wishlist_counts(request):
    if request.user.is_authenticated:
        # Get the user's cart
        cart = Cart.objects.filter(user=request.user).first()
        
        # Count CartItems in that cart
        if cart:
            cart_count = CartItem.objects.filter(cart=cart).count()
        else:
            cart_count = 0

        # Count wishlist items
        wishlist_count = Wishlist.objects.filter(user=request.user).count()
    else:
        cart_count = 0
        wishlist_count = 0

    return {
        'cart_count': cart_count,
        'wishlist_count': wishlist_count,
    }
