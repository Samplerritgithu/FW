document.addEventListener('DOMContentLoaded', function () {
    const addCategoryBtn = document.getElementById('addCategoryBtn');
    const categoryModal = document.getElementById('categoryModal');
    const closeCategoryModal = document.getElementById('closeCategoryModal');
    const cancelCategoryBtn = document.getElementById('cancelCategoryBtn');
    const categoryForm = document.getElementById('categoryForm');
    const categorySelect = document.getElementById(CATEGORY_SELECT_ID || 'id_category');
    const formErrors = document.getElementById('categoryFormErrors');

    // Open modal
    if (addCategoryBtn) {
        addCategoryBtn.addEventListener('click', function () {
            categoryModal.classList.add('active');
        });
    }



    // Close modal
    function closeModal() {
        categoryModal.classList.remove('active');
        categoryForm.reset();
        formErrors.innerHTML = '';
    }

    if (closeCategoryModal) {
        closeCategoryModal.addEventListener('click', closeModal);
    }
    if (cancelCategoryBtn) {
        cancelCategoryBtn.addEventListener('click', closeModal);
    }

    // Close on overlay click
    categoryModal.addEventListener('click', function (e) {
        if (e.target === categoryModal) {
            closeModal();
        }
    });

    // Handle form submission
    if (categoryForm) {
        categoryForm.addEventListener('submit', function (e) {
            e.preventDefault();

            const formData = new FormData(categoryForm);
            formErrors.innerHTML = '';

            // Handle checkbox - if not checked, it won't be in formData
            const isActiveCheckbox = document.getElementById('category_is_active');
            if (isActiveCheckbox && !isActiveCheckbox.checked) {
                formData.set('is_active', 'false');
            } else if (isActiveCheckbox && isActiveCheckbox.checked) {
                formData.set('is_active', 'true');
            }

            fetch(CATEGORY_CREATE_URL, {
                method: 'POST',
                body: formData,
                headers: {
                    'X-CSRFToken': document.querySelector('[name=csrfmiddlewaretoken]').value
                }
            })
                .then(response => {
                    // Check if response is ok
                    if (!response.ok) {
                        return response.json().then(data => {
                            throw new Error(JSON.stringify(data));
                        });
                    }
                    return response.json();
                })
                .then(data => {
                    if (data.success) {
                        // Add new option to select dropdown (without auto-selecting)
                        const option = document.createElement('option');
                        option.value = data.category.id;
                        option.textContent = data.category.name;
                        // Don't auto-select - just add to dropdown
                        if (categorySelect) {
                            categorySelect.appendChild(option);
                        }

                        // Show toastr success notification
                        if (typeof toastr !== 'undefined') {
                            toastr.success(data.message, 'Category Created');
                        }

                        // Close modal immediately
                        closeModal();
                    } else {
                        // Show errors in modal and toastr
                        let errorMessages = [];
                        if (data.errors) {
                            for (let field in data.errors) {
                                const errors = Array.isArray(data.errors[field]) ? data.errors[field] : [data.errors[field]];
                                errors.forEach(error => {
                                    errorMessages.push(field + ': ' + error);
                                });
                            }
                        } else {
                            errorMessages.push('Unknown error occurred');
                        }

                        // Show in modal
                        let errorHtml = '<div class="category-error-message"><strong>Please correct the following errors:</strong><ul>';
                        errorMessages.forEach(msg => {
                            errorHtml += '<li>' + msg + '</li>';
                        });
                        errorHtml += '</ul></div>';
                        formErrors.innerHTML = errorHtml;

                        // Show toastr error
                        if (typeof toastr !== 'undefined') {
                            toastr.error(errorMessages.join('<br>'), 'Error Creating Category');
                        }
                    }
                })
                .catch(error => {
                    let errorMessage = 'An error occurred. Please try again.';
                    try {
                        const errorData = JSON.parse(error.message);
                        if (errorData.errors) {
                            errorMessage = 'Errors: ' + JSON.stringify(errorData.errors);
                        }
                    } catch (e) {
                        // Use default error message
                    }
                    formErrors.innerHTML = '<div class="category-error-message">' + errorMessage + '</div>';
                    if (typeof toastr !== 'undefined') {
                        toastr.error(errorMessage, 'Error');
                    }
                    console.error('Error:', error);
                });
        });
    }
});
