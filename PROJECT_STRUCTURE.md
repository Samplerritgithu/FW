# FurnitureWorld - Project Structure Documentation

## Overview
Production-ready Django ecommerce platform for furniture retail, similar to Urban Ladder/Pepperfry.
**Current Status:** MVP (Homepage Demo) - Scalable for full ecommerce

---

## 📁 Project Structure

```
FW/                                    # Root project directory
│
├── FW/                               # Django project configuration
│   ├── __init__.py
│   ├── settings.py                   # Main settings (PostgreSQL-ready)
│   ├── urls.py                       # Root URL configuration
│   ├── wsgi.py                       # WSGI config for deployment
│   └── asgi.py                       # ASGI config for async
│
├── FWapp/                            # Main application (All modules)
│   ├── __init__.py
│   ├── models.py                     # Database models (see below)
│   ├── views.py                      # View functions & class-based views
│   ├── urls.py                       # App-level URL routing
│   ├── admin.py                      # Django admin configuration
│   ├── apps.py                       # App configuration
│   ├── tests.py                      # Unit tests (TODO)
│   └── migrations/                   # Database migrations
│
├── templates/                        # Project-wide templates
│   ├── base.html                     # Base template (navigation, footer)
│   ├── core/                         # Core module templates
│   │   ├── home.html                 # Homepage (Hero, Featured, Categories)
│   │   ├── about.html                # About Us page
│   │   └── contact.html              # Contact page
│   ├── catalog/                      # Product catalog templates
│   │   ├── product_list.html         # All products listing
│   │   ├── product_detail.html       # Individual product page
│   │   └── category_products.html    # Category-filtered products
│   ├── accounts/                     # User account templates
│   │   ├── profile.html              # User profile (TODO Phase 2)
│   │   └── orders.html               # Order history (TODO Phase 2)
│   ├── cart/                         # Shopping cart templates
│   │   └── cart.html                 # Cart page (TODO Phase 2)
│   ├── orders/                       # Order templates (Future)
│   └── payments/                     # Payment templates (Future)
│
├── static/                           # Static files (CSS, JS, Images)
│   ├── css/
│   │   └── style.css                 # Main stylesheet (production-ready)
│   ├── js/
│   │   └── main.js                   # JavaScript functionality
│   └── images/                       # Static images (logos, icons)
│
├── media/                            # User-uploaded content
│   └── products/                     # Product images uploaded via admin
│
├── manage.py                         # Django management script
└── db.sqlite3                        # SQLite database (dev only)
```

---

## 🗄️ Database Schema (Models)

### CATALOG MODULE
1. **Category** - Product categories (hierarchical)
   - Fields: name, slug, parent, description, image, is_active
   - Features: Parent-child relationships for subcategories

2. **Product** - Main product model
   - Fields: name, slug, SKU, category, description, pricing, inventory
   - Pricing: price, compare_price (for discounts), cost_price
   - Features: JSON specifications, SEO fields, featured flag
   - Indexes: slug, SKU, category, active status

3. **ProductImage** - Multiple images per product
   - Fields: product, image, alt_text, is_primary, order
   - Features: Image ordering, primary image selection

### ACCOUNTS MODULE
4. **UserProfile** - Extended user information
   - Links to Django's built-in User model
   - Fields: phone, date_of_birth, newsletter preferences

5. **Address** - User shipping/billing addresses
   - Fields: Full address details, address_type, is_default
   - Features: Multiple addresses per user

6. **Wishlist** - Saved favorite products
   - Fields: user, product, created_at

### CART MODULE (Future - Phase 2)
7. **Cart** - Shopping cart sessions
8. **CartItem** - Items in cart

### ORDERS MODULE (Future - Phase 2)
9. **Order** - Order management
10. **OrderItem** - Individual order items

### PAYMENTS MODULE (Future - Phase 3)
11. **Payment** - Payment transactions

---

## 🔗 URL Structure

```
Homepage:           /
About:              /about/
Contact:            /contact/

Products:           /products/
Product Detail:     /products/<slug>/
Category:           /category/<slug>/

User Profile:       /accounts/profile/    (TODO Phase 2)
Orders:             /accounts/orders/     (TODO Phase 2)

Cart:               /cart/                (TODO Phase 2)
Checkout:           /checkout/            (TODO Phase 2)

Admin Panel:        /admin/
```

---

## 🎨 Frontend Components

### Base Template (base.html)
- Header with navigation
- Mobile-responsive menu
- Search, Cart, Wishlist icons
- Category dropdown
- Footer with company info, links, newsletter
- Django messages display

### Homepage (home.html)
- Hero section with CTA
- Featured categories grid
- Featured products showcase
- USP features (delivery, returns, quality)
- Customer testimonials
- Newsletter signup

### Styling (style.css)
- CSS Custom Properties (variables)
- Responsive grid layouts
- Product card hover effects
- Mobile-first responsive design
- Professional color scheme

---

## ⚙️ Configuration Highlights

### settings.py
- **Database:** SQLite (dev), PostgreSQL-ready (production)
- **Static Files:** Configured with STATIC_ROOT and STATICFILES_DIRS
- **Media Files:** MEDIA_ROOT and MEDIA_URL configured
- **Templates:** Project-level templates directory
- **Security:** Settings documented for production deployment

### Admin Interface
- Custom admin configuration for all models
- Inline editing for related objects (images, cart items)
- List filters, search fields, and ordering
- Optimized queries with select_related
- Custom admin site branding

---

## 🚀 Next Steps (Future Phases)

### Phase 2 - User & Cart
- [ ] User authentication (login, register, logout)
- [ ] Shopping cart functionality (add, update, remove)
- [ ] Wishlist management
- [ ] Product search and filters
- [ ] User profile editing

### Phase 3 - Orders & Checkout
- [ ] Checkout process
- [ ] Order placement
- [ ] Order tracking
- [ ] Email notifications

### Phase 4 - Payments
- [ ] Payment gateway integration (Razorpay/Stripe)
- [ ] Invoice generation
- [ ] Refund management

### Phase 5 - Advanced Features
- [ ] Product reviews and ratings
- [ ] Advanced search with filters
- [ ] Recommendation engine
- [ ] Admin analytics dashboard

---

## 📝 Development Commands

```bash
# Create and apply migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser for admin access
python manage.py createsuperuser

# Run development server
python manage.py runserver

# Collect static files (production)
python manage.py collectstatic

# Create sample data (TODO: Create management command)
python manage.py create_sample_data
```

---

## 🔒 Production Deployment Checklist

- [ ] Set DEBUG = False
- [ ] Update SECRET_KEY (use environment variable)
- [ ] Configure ALLOWED_HOSTS
- [ ] Switch to PostgreSQL database
- [ ] Configure static file serving (nginx/whitenoise)
- [ ] Enable security settings (SSL, CSRF, XSS protection)
- [ ] Set up logging
- [ ] Configure email backend
- [ ] Set up media file storage (S3/Cloud Storage)
- [ ] Add monitoring and error tracking (Sentry)

---

## 📚 Technology Stack

- **Backend:** Django 5.2
- **Database:** SQLite (dev) / PostgreSQL (production)
- **Frontend:** Django Templates, HTML5, CSS3, JavaScript
- **Styling:** Custom CSS with CSS Variables
- **Admin:** Django Admin (customized)

---

**Project Status:** ✅ MVP Ready for Demo
**Last Updated:** January 2026

