# 🪑 FurnitureWorld - Django Ecommerce Platform

A production-ready Django ecommerce platform for furniture retail, similar to Urban Ladder and Pepperfry.

**Current Status:** ✅ MVP Demo Ready (Homepage + Product Catalog)

---

## 🎯 Project Overview

### What's Implemented (MVP)

✅ **Complete Project Structure**
- Django 5.2 project with modular app architecture
- PostgreSQL-ready database configuration
- Static and media files configured
- Production-ready settings structure

✅ **Database Models (6 Modules)**
- **Catalog:** Categories, Products, Product Images
- **Accounts:** User Profiles, Addresses, Wishlist
- **Cart:** Shopping cart structure (ready for Phase 2)
- **Orders:** Order management structure (ready for Phase 2)
- **Payments:** Payment processing structure (ready for Phase 3)

✅ **Views & URLs**
- Homepage with hero, categories, featured products
- Product listing with filtering
- Individual product detail pages
- Category-specific product pages
- About & Contact pages (placeholders)

✅ **Templates**
- Responsive base template with navigation and footer
- Homepage with modern design
- Product listing and detail templates
- Mobile-friendly responsive design

✅ **Admin Panel**
- Fully configured Django admin
- Inline editing for product images
- Custom filters and search
- Optimized database queries

✅ **Frontend Assets**
- Professional CSS with modern design
- JavaScript for interactivity
- Responsive layouts for all screen sizes

---

## 📁 Project Structure

```
FW/
├── FW/                          # Django project configuration
│   ├── settings.py              # Main settings (PostgreSQL-ready)
│   ├── urls.py                  # Root URL configuration
│   ├── wsgi.py & asgi.py        # Deployment configurations
│
├── FWapp/                       # Main application
│   ├── models.py                # 11 models across 6 modules
│   ├── views.py                 # Function & class-based views
│   ├── urls.py                  # URL routing
│   ├── admin.py                 # Custom admin configuration
│   └── migrations/              # Database migrations
│
├── templates/                   # Django templates
│   ├── base.html                # Base template
│   ├── core/                    # Homepage, About, Contact
│   ├── catalog/                 # Product pages
│   ├── accounts/                # User pages (future)
│   ├── cart/                    # Cart pages (future)
│   ├── orders/                  # Order pages (future)
│   └── payments/                # Payment pages (future)
│
├── static/                      # Static files
│   ├── css/style.css            # Complete stylesheet
│   ├── js/main.js               # JavaScript functionality
│   └── images/                  # Static images
│
├── media/                       # User uploads
│   └── products/                # Product images
│
├── requirements.txt             # Python dependencies
├── SETUP_GUIDE.md              # Detailed setup instructions
├── PROJECT_STRUCTURE.md        # Architecture documentation
└── manage.py                   # Django management script
```

---

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Setup Database
```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Create Admin User
```bash
python manage.py createsuperuser
```

### 4. Run Server
```bash
python manage.py runserver
```

### 5. Access Application
- **Homepage:** http://127.0.0.1:8000/
- **Admin Panel:** http://127.0.0.1:8000/admin/

---

## 📊 Database Schema

### Catalog Module
- **Category** - Hierarchical product categories
- **Product** - Main product model with pricing, inventory, specs
- **ProductImage** - Multiple images per product

### Accounts Module
- **UserProfile** - Extended user information
- **Address** - Shipping/billing addresses
- **Wishlist** - User saved products

### Cart Module (Future)
- **Cart** - Shopping cart sessions
- **CartItem** - Cart items

### Orders Module (Future)
- **Order** - Order management
- **OrderItem** - Order line items

### Payments Module (Future)
- **Payment** - Transaction records

---

## 🎨 Features

### Current (MVP)
- ✅ Homepage with hero section
- ✅ Featured products showcase
- ✅ Category browsing
- ✅ Product listing with filters
- ✅ Product detail pages
- ✅ Responsive design
- ✅ Admin panel for content management

### Phase 2 (Planned)
- 🔲 User authentication (login/register)
- 🔲 Shopping cart functionality
- 🔲 Wishlist management
- 🔲 Product search
- 🔲 User profile editing

### Phase 3 (Planned)
- 🔲 Checkout process
- 🔲 Order placement & tracking
- 🔲 Payment gateway integration
- 🔲 Email notifications

### Phase 4 (Planned)
- 🔲 Product reviews & ratings
- 🔲 Advanced filtering
- 🔲 Recommendations
- 🔲 Analytics dashboard

---

## 🛠️ Technology Stack

- **Backend:** Django 5.2
- **Database:** SQLite (dev) / PostgreSQL (production-ready)
- **Frontend:** Django Templates, HTML5, CSS3, JavaScript
- **Admin:** Django Admin (customized)
- **Image Processing:** Pillow

---

## 📖 Documentation

- **[SETUP_GUIDE.md](SETUP_GUIDE.md)** - Step-by-step setup instructions
- **[PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)** - Detailed architecture documentation
- **requirements.txt** - Python dependencies with comments

---

## 🎯 Design Philosophy

### Clean Architecture
- Modular structure with clear separation of concerns
- Models organized by business functionality
- Reusable templates with base inheritance
- Scalable URL routing

### Production-Ready
- PostgreSQL-ready database configuration
- Static and media files properly configured
- Security settings documented
- Environment-based settings structure

### Scalable
- Foundation for full ecommerce functionality
- Models designed for future features
- Database indexes for performance
- Optimized admin queries

### Best Practices
- Django naming conventions
- Comprehensive comments
- SEO-friendly templates
- Mobile-first responsive design

---

## 🔧 Common Tasks

### Add Products
1. Access admin: http://127.0.0.1:8000/admin/
2. Navigate to: Products → Add Product
3. Fill in details and upload images
4. Check "Is featured" for homepage display

### Add Categories
1. Access admin: Catalog → Categories → Add
2. Enter name (slug auto-generates)
3. Optional: Set parent category for hierarchy

### Customize Styling
- Edit `static/css/style.css`
- Modify CSS variables in `:root` section
- Colors, spacing, fonts all customizable

### Modify Templates
- Base layout: `templates/base.html`
- Homepage: `templates/core/home.html`
- Products: `templates/catalog/`

---

## 🐛 Troubleshooting

**Import warnings in linter:**
- These are environment-specific
- Won't affect actual Django execution
- Install Django in your linter environment to resolve

**Static files not loading:**
- Check `DEBUG = True` in development
- Run `python manage.py collectstatic` for production

**Images not displaying:**
- Verify media files configuration in settings.py
- Ensure images uploaded via admin panel

See [SETUP_GUIDE.md](SETUP_GUIDE.md) for more troubleshooting tips.

---

## 📈 Next Steps

1. **Add Sample Data**
   - Create categories (Sofas, Beds, Tables, etc.)
   - Add 20-30 products with images
   - Mark some as featured

2. **Test All Features**
   - Browse all pages
   - Test product filtering
   - Check responsive design
   - Verify admin functionality

3. **Customize Branding**
   - Update site name and logo
   - Modify color scheme
   - Add actual images

4. **Plan Phase 2**
   - User authentication system
   - Shopping cart functionality
   - Wishlist features

---

## 👨‍💻 Development

### Project Created
- January 2026
- Django 5.2
- Python 3.10+

### Architecture
- Single app (FWapp) with modular structure
- All functionality organized by business module
- Scalable for growth to multi-app architecture if needed

### Code Quality
- Comprehensive inline comments
- Descriptive function/class names
- Django best practices followed
- Production-ready configuration

---

## 📄 License

This is an MVP demo project for educational/commercial use.

---

## 🙏 Acknowledgments

Inspired by:
- Urban Ladder (https://www.urbanladder.com/)
- Pepperfry (https://www.pepperfry.com/)

Built with Django framework following best practices and production-ready patterns.

---

**Status:** ✅ MVP Complete - Ready for Demo
**Version:** 1.0.0
**Last Updated:** January 12, 2026

For detailed setup instructions, see [SETUP_GUIDE.md](SETUP_GUIDE.md)
For architecture details, see [PROJECT_STRUCTURE.md](PROJECT_STRUCTURE.md)

