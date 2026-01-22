
    const heroCarousel = document.querySelector('.hero-carousel');
    
    if (heroCarousel) {
        const slides = heroCarousel.querySelectorAll('.carousel-slide');
        const slidesContainer = heroCarousel.querySelector('.carousel-slides');
        let currentSlide = 0;
        let autoSlideInterval;
        const autoSlideDelay = 5000; // 5 seconds
        
        // Create navigation dots
        const dotsContainer = document.createElement('div');
        dotsContainer.className = 'carousel-dots';
        slides.forEach((_, index) => {
            const dot = document.createElement('button');
            dot.className = 'carousel-dot' + (index === 0 ? ' active' : '');
            dot.setAttribute('aria-label', `Go to slide ${index + 1}`);
            dot.addEventListener('click', () => goToSlide(index));
            dotsContainer.appendChild(dot);
        });
        heroCarousel.appendChild(dotsContainer);
        
        // Create navigation arrows
        const prevArrow = document.createElement('button');
        prevArrow.className = 'carousel-arrow prev';
        prevArrow.innerHTML = '‹';
        prevArrow.setAttribute('aria-label', 'Previous slide');
        prevArrow.addEventListener('click', () => {
            goToSlide(currentSlide - 1);
            resetAutoSlide();
        });
        
        const nextArrow = document.createElement('button');
        nextArrow.className = 'carousel-arrow next';
        nextArrow.innerHTML = '›';
        nextArrow.setAttribute('aria-label', 'Next slide');
        nextArrow.addEventListener('click', () => {
            goToSlide(currentSlide + 1);
            resetAutoSlide();
        });
        
        heroCarousel.appendChild(prevArrow);
        heroCarousel.appendChild(nextArrow);
        
        // Go to specific slide
        function goToSlide(index) {
            // Handle wrapping
            if (index < 0) {
                index = slides.length - 1;
            } else if (index >= slides.length) {
                index = 0;
            }
            
            // Update slides
            slides[currentSlide].classList.remove('active');
            slides[index].classList.add('active');
            
            // Update dots
            const dots = dotsContainer.querySelectorAll('.carousel-dot');
            dots[currentSlide].classList.remove('active');
            dots[index].classList.add('active');
            
            currentSlide = index;
        }
        
        // Auto-slide functionality
        function startAutoSlide() {
            autoSlideInterval = setInterval(() => {
                goToSlide(currentSlide + 1);
            }, autoSlideDelay);
        }
        
        function resetAutoSlide() {
            clearInterval(autoSlideInterval);
            startAutoSlide();
        }
        
        // Start auto-sliding
        startAutoSlide();
        
        // Pause on hover
        heroCarousel.addEventListener('mouseenter', () => {
            clearInterval(autoSlideInterval);
        });
        
        heroCarousel.addEventListener('mouseleave', () => {
            startAutoSlide();
        });
        
        // Keyboard navigation
        heroCarousel.setAttribute('tabindex', '0');
        heroCarousel.addEventListener('keydown', (e) => {
            if (e.key === 'ArrowLeft') {
                goToSlide(currentSlide - 1);
                resetAutoSlide();
            } else if (e.key === 'ArrowRight') {
                goToSlide(currentSlide + 1);
                resetAutoSlide();
            }
        });
        
        // Touch/Swipe support
        let touchStartX = 0;
        let touchEndX = 0;
        
        heroCarousel.addEventListener('touchstart', (e) => {
            touchStartX = e.changedTouches[0].screenX;
        }, { passive: true });
        
        heroCarousel.addEventListener('touchend', (e) => {
            touchEndX = e.changedTouches[0].screenX;
            handleSwipe();
        }, { passive: true });
        
        function handleSwipe() {
            const swipeThreshold = 50;
            const diff = touchStartX - touchEndX;
            
            if (Math.abs(diff) > swipeThreshold) {
                if (diff > 0) {
                    // Swipe left - next slide
                    goToSlide(currentSlide + 1);
                } else {
                    // Swipe right - previous slide
                    goToSlide(currentSlide - 1);
                }
                resetAutoSlide();
            }
        }
    }
     function updateBadge(id) {
        const badge = document.getElementById(id);
        if (badge) {
            badge.innerText = parseInt(badge.innerText) + 1;
        }
    }

    document.querySelectorAll(".add-to-cart").forEach(btn => {
        btn.addEventListener("click", function (e) {
            e.preventDefault();

            fetch(this.dataset.url)
                .then(response => response.json())
                .then(data => {
                    if (data.success) {
                        updateBadge("cart-count");
                    }
                });
        });
    });

    document.querySelectorAll(".add-to-wishlist").forEach(btn => {
        btn.addEventListener("click", function (e) {
            e.preventDefault();

            fetch(this.dataset.url)
                .then(response => response.json())
                .then(data => {
                    if (data.success) {
                        updateBadge("wishlist-count");
                    }
                });
        });
    });
    const mobileMenuToggle = document.querySelector('.mobile-menu-toggle');
    const navMenu = document.querySelector('.nav-menu');
    
    if (mobileMenuToggle && navMenu) {
        mobileMenuToggle.addEventListener('click', function() {
            navMenu.classList.toggle('active');
        });
    }

    const closeButtons = document.querySelectorAll('.close-btn');
    
    closeButtons.forEach(button => {
        button.addEventListener('click', function() {
            const alert = this.closest('.alert');
            if (alert) {
                alert.style.opacity = '0';
                setTimeout(() => {
                    alert.remove();
                }, 300);
            }
        });
    });
    
    // Auto-dismiss alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.opacity = '0';
            setTimeout(() => {
                alert.remove();
            }, 300);
        }, 5000);
    });
    

    const anchorLinks = document.querySelectorAll('a[href^="#"]');
    
    anchorLinks.forEach(link => {
        link.addEventListener('click', function(e) {
            const href = this.getAttribute('href');
            
            // Skip if it's just "#"
            if (href === '#') {
                e.preventDefault();
                return;
            }
            
            const target = document.querySelector(href);
            
            if (target) {
                e.preventDefault();
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });
    

    

    function addToCart(productId, quantity = 1) {
        console.log(`Adding product ${productId} to cart with quantity ${quantity}`);
        // TODO: Send AJAX request to backend
        // TODO: Update cart badge count
        // TODO: Show success message
    }
    

    function updateCartItem(itemId, quantity) {
        console.log(`Updating cart item ${itemId} to quantity ${quantity}`);
        // TODO: Send AJAX request to backend
        // TODO: Update cart total
    }
    
 
    function removeFromCart(itemId) {
        console.log(`Removing item ${itemId} from cart`);
        // TODO: Send AJAX request to backend
        // TODO: Update cart badge count
    }

    function addToWishlist(productId) {
        console.log(`Adding product ${productId} to wishlist`);
        // TODO: Send AJAX request to backend
        // TODO: Update wishlist badge count
        // TODO: Show success message
    }
    

    function removeFromWishlist(productId) {
        console.log(`Removing product ${productId} from wishlist`);

    }

    function searchProducts(query) {
        console.log(`Searching for: ${query}`);
        // TODO: Implement search functionality with AJAX
    }

    function showNotification(message, type = 'info') {
        const messagesContainer = document.querySelector('.messages-container');
        
        if (!messagesContainer) {
            const container = document.createElement('div');
            container.className = 'messages-container';
            document.body.appendChild(container);
        }
        
        const alert = document.createElement('div');
        alert.className = `alert alert-${type}`;
        alert.innerHTML = `
            ${message}
            <button class="close-btn">&times;</button>
        `;
        
        messagesContainer.appendChild(alert);
        
        // Add close functionality
        const closeBtn = alert.querySelector('.close-btn');
        closeBtn.addEventListener('click', function() {
            alert.style.opacity = '0';
            setTimeout(() => alert.remove(), 300);
        });
        
        // Auto-dismiss after 5 seconds
        setTimeout(() => {
            alert.style.opacity = '0';
            setTimeout(() => alert.remove(), 300);
        }, 5000);
    }

    function getCsrfToken() {
        const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]');
        return csrfToken ? csrfToken.value : '';
    }

    async function makeRequest(url, method = 'GET', data = null) {
        const options = {
            method: method,
            headers: {
                'Content-Type': 'application/json',
                'X-CSRFToken': getCsrfToken()
            }
        };
        
        if (data && method !== 'GET') {
            options.body = JSON.stringify(data);
        }
        
        try {
            const response = await fetch(url, options);
            return await response.json();
        } catch (error) {
            console.error('Request failed:', error);
            showNotification('An error occurred. Please try again.', 'error');
            return null;
        }
    }
 


