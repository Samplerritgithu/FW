# FurnitureWorld - Setup Guide

## Quick Start Guide for MVP Demo

Follow these steps to set up and run the furniture ecommerce platform on your local machine.

---

## 📋 Prerequisites

- Python 3.10 or higher
- pip (Python package installer)
- Git (optional, for version control)

---

## 🚀 Installation Steps

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

This will install:
- Django 5.2
- Pillow (for image handling)
- psycopg2 (PostgreSQL support)

### 2. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

This creates all necessary database tables based on the models.

### 3. Create Superuser (Admin Access)

```bash
python manage.py createsuperuser
```

Enter your desired:
- Username
- Email address
- Password

### 4. Run Development Server

```bash
python manage.py runserver
```

The server will start at: http://127.0.0.1:8000/

---

## 🎯 Accessing the Application

### Frontend (Homepage)
- **URL:** http://127.0.0.1:8000/
- **Features:** Hero section, categories, featured products (empty until data added)

### Django Admin Panel
- **URL:** http://127.0.0.1:8000/admin/
- **Login:** Use the superuser credentials you created
- **Purpose:** Add products, categories, manage content

---

## 📦 Adding Sample Data

### Via Django Admin

1. **Go to Admin Panel:** http://127.0.0.1:8000/admin/
2. **Add Categories:**
   - Navigate to: Catalog → Categories → Add
   - Example categories:
     - Sofas & Couches
     - Beds & Mattresses
     - Dining Tables
     - Chairs & Seating
     - Storage & Cabinets
     - Office Furniture

3. **Add Products:**
   - Navigate to: Catalog → Products → Add
   - Fill in required fields:
     - Name (e.g., "Modern 3-Seater Sofa")
     - SKU (e.g., "SF001")
     - Category (select from dropdown)
     - Price (e.g., 45000)
     - Description
     - Stock quantity
   - Check "Is active" and "Is featured" (for homepage display)
   - Add product images using the inline image section

4. **View on Website:**
   - Go to homepage to see featured products
   - Navigate to Products page to see all products

---

## 🗂️ Project Structure Overview

```
FW/
├── FW/                    # Project settings
│   └── settings.py        # Main configuration
├── FWapp/                 # Main application
│   ├── models.py          # Database models
│   ├── views.py           # View logic
│   ├── urls.py            # URL routing
│   └── admin.py           # Admin configuration
├── templates/             # HTML templates
│   ├── base.html          # Base layout
│   ├── core/              # Core pages (home, about, contact)
│   └── catalog/           # Product pages
├── static/                # CSS, JS, images
│   ├── css/style.css      # Main stylesheet
│   └── js/main.js         # JavaScript
├── media/                 # Uploaded files (product images)
└── manage.py              # Django management
```

---

## 🎨 Customization

### Change Site Branding

**Admin Panel:**
- Edit `FWapp/admin.py`
- Update: `admin.site.site_header`, `site_title`, `index_title`

**Frontend:**
- Edit `templates/base.html`
- Update logo section: `<h1>🪑 FurnitureWorld</h1>`

### Modify Colors/Styling

- Edit `static/css/style.css`
- Modify CSS variables in `:root` section:
  ```css
  :root {
      --primary-color: #2c3e50;
      --secondary-color: #e67e22;
      --accent-color: #3498db;
  }
  ```

### Add Custom Pages

1. Create view in `FWapp/views.py`
2. Create template in `templates/core/`
3. Add URL pattern in `FWapp/urls.py`

---

## 🔧 Common Commands

```bash
# Create new migrations after model changes
python manage.py makemigrations

# Apply migrations
python manage.py migrate

# Create superuser
python manage.py createsuperuser

# Run development server
python manage.py runserver

# Run on specific port
python manage.py runserver 8080

# Shell access (for testing queries)
python manage.py shell

# Collect static files (for production)
python manage.py collectstatic
```

---

## 🐛 Troubleshooting

### Issue: "No module named 'PIL'"
**Solution:** Install Pillow
```bash
pip install Pillow
```

### Issue: Static files not loading
**Solution:** Check settings.py
- Verify `STATIC_URL` and `STATICFILES_DIRS` are configured
- In production, run: `python manage.py collectstatic`

### Issue: Images not displaying
**Solution:** Check media configuration
- Verify `MEDIA_URL` and `MEDIA_ROOT` in settings.py
- Ensure `DEBUG = True` for development (media serving)

### Issue: Page not found (404)
**Solution:** Check URL configuration
- Verify URL pattern exists in `FWapp/urls.py`
- Check namespace: use `'FWapp:home'` not just `'home'`

---

## 📊 Testing the MVP

### Checklist:
- [ ] Homepage loads with hero section
- [ ] Categories section displays
- [ ] Featured products show (after adding via admin)
- [ ] Navigation links work
- [ ] Product listing page works
- [ ] Individual product detail page works
- [ ] Admin panel accessible
- [ ] Can add products via admin
- [ ] Product images display correctly
- [ ] Footer displays properly
- [ ] Responsive design works on mobile

---

## 🚀 Next Steps After Setup

1. **Add Sample Data:**
   - Create 5-10 categories
   - Add 20-30 products with images
   - Mark some products as "featured"

2. **Test All Pages:**
   - Homepage
   - Product listing
   - Product details
   - Category pages
   - About/Contact pages

3. **Customize Branding:**
   - Update site name
   - Modify colors
   - Add logo image

4. **Plan Phase 2:**
   - User authentication
   - Shopping cart
   - Wishlist functionality

---

## 📞 Support

For issues or questions:
- Check `PROJECT_STRUCTURE.md` for detailed documentation
- Review Django documentation: https://docs.djangoproject.com/
- Check model definitions in `FWapp/models.py`

---

**Project Status:** ✅ Ready for MVP Demo
**Version:** 1.0.0 (MVP)
**Last Updated:** January 2026

