// Main JavaScript for Hotel Management System

// CSRF Token Setup for AJAX
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

const csrftoken = getCookie('csrftoken');

// Setup AJAX with CSRF token
$.ajaxSetup({
    beforeSend: function(xhr, settings) {
        if (!(/^http:.*/.test(settings.url) || /^https:.*/.test(settings.url))) {
            xhr.setRequestHeader("X-CSRFToken", csrftoken);
        }
    }
});

// Show loading spinner
function showLoading() {
    let spinner = document.querySelector('.spinner-overlay');
    if (!spinner) {
        spinner = document.createElement('div');
        spinner.className = 'spinner-overlay';
        spinner.innerHTML = '<div class="spinner-border text-light" role="status"><span class="visually-hidden">Loading...</span></div>';
        document.body.appendChild(spinner);
    }
    spinner.classList.add('active');
}

// Hide loading spinner
function hideLoading() {
    const spinner = document.querySelector('.spinner-overlay');
    if (spinner) {
        spinner.classList.remove('active');
    }
}

// Show toast notification
function showToast(message, type = 'info') {
    const toastContainer = document.getElementById('toastContainer') || createToastContainer();
    
    const toast = document.createElement('div');
    toast.className = `toast align-items-center text-white bg-${type} border-0`;
    toast.setAttribute('role', 'alert');
    toast.setAttribute('aria-live', 'assertive');
    toast.setAttribute('aria-atomic', 'true');
    
    toast.innerHTML = `
        <div class="d-flex">
            <div class="toast-body">${message}</div>
            <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
        </div>
    `;
    
    toastContainer.appendChild(toast);
    const bsToast = new bootstrap.Toast(toast);
    bsToast.show();
    
    toast.addEventListener('hidden.bs.toast', () => {
        toast.remove();
    });
}

function createToastContainer() {
    const container = document.createElement('div');
    container.id = 'toastContainer';
    container.className = 'toast-container position-fixed top-0 end-0 p-3';
    container.style.zIndex = '9999';
    document.body.appendChild(container);
    return container;
}

// Room Availability Check
function checkRoomAvailability(roomId, checkIn, checkOut) {
    return $.ajax({
        url: '/rooms/api/check-availability/',
        method: 'GET',
        data: {
            room_id: roomId,
            check_in: checkIn,
            check_out: checkOut
        }
    });
}

// Calculate Booking Price
function calculateBookingPrice(roomId, checkIn, checkOut) {
    return $.ajax({
        url: '/bookings/api/calculate-price/',
        method: 'GET',
        data: {
            room_id: roomId,
            check_in: checkIn,
            check_out: checkOut
        }
    });
}

// Format currency
function formatCurrency(amount) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD'
    }).format(amount);
}

// Format date
function formatDate(dateString) {
    const options = { year: 'numeric', month: 'long', day: 'numeric' };
    return new Date(dateString).toLocaleDateString('en-US', options);
}

// Confirm action
function confirmAction(message) {
    return confirm(message);
}

// Auto-dismiss alerts
document.addEventListener('DOMContentLoaded', function() {
    // Auto-dismiss alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert:not(.alert-permanent)');
    alerts.forEach(alert => {
        setTimeout(() => {
            const bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });
    
    // Initialize tooltips
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
    
    // Initialize popovers
    const popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    popoverTriggerList.map(function (popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });
});

// Handle booking form submission
$(document).on('submit', '.booking-form', function(e) {
    const form = $(this);
    const submitBtn = form.find('button[type="submit"]');
    
    submitBtn.prop('disabled', true);
    submitBtn.html('<span class="spinner-border spinner-border-sm me-2"></span>Processing...');
});

// Handle payment initialization
$(document).on('click', '.initiate-payment-btn', function(e) {
    e.preventDefault();
    const btn = $(this);
    const bookingNumber = btn.data('booking');
    
    if (confirmAction('Proceed to payment?')) {
        showLoading();
        window.location.href = `/payments/initiate/${bookingNumber}/`;
    }
});

// Handle booking cancellation
$(document).on('click', '.cancel-booking-btn', function(e) {
    e.preventDefault();
    const btn = $(this);
    const bookingNumber = btn.data('booking');
    
    if (confirmAction('Are you sure you want to cancel this booking?')) {
        showLoading();
        
        $.ajax({
            url: `/bookings/${bookingNumber}/cancel/`,
            method: 'POST',
            success: function(response) {
                hideLoading();
                showToast('Booking cancelled successfully', 'success');
                setTimeout(() => {
                    location.reload();
                }, 1500);
            },
            error: function(xhr) {
                hideLoading();
                showToast('Failed to cancel booking', 'danger');
            }
        });
    }
});

// Image preview for file uploads
$(document).on('change', 'input[type="file"]', function(e) {
    const file = e.target.files[0];
    const preview = $(this).data('preview');
    
    if (file && preview) {
        const reader = new FileReader();
        reader.onload = function(e) {
            $(preview).attr('src', e.target.result);
        };
        reader.readAsDataURL(file);
    }
});

// Search functionality
let searchTimeout;
$(document).on('input', '.search-input', function() {
    clearTimeout(searchTimeout);
    const searchTerm = $(this).val();
    const searchUrl = $(this).data('search-url');
    
    searchTimeout = setTimeout(() => {
        if (searchTerm.length >= 3) {
            window.location.href = `${searchUrl}?search=${searchTerm}`;
        }
    }, 500);
});

// Rating stars
$(document).on('click', '.rating-star', function() {
    const rating = $(this).data('rating');
    const container = $(this).closest('.rating-container');
    const input = container.find('input[name="rating"]');
    
    input.val(rating);
    
    container.find('.rating-star').each(function(index) {
        if (index < rating) {
            $(this).removeClass('bi-star').addClass('bi-star-fill');
        } else {
            $(this).removeClass('bi-star-fill').addClass('bi-star');
        }
    });
});

// Smooth scroll
$(document).on('click', 'a[href^="#"]', function(e) {
    const target = $(this.getAttribute('href'));
    if (target.length) {
        e.preventDefault();
        $('html, body').stop().animate({
            scrollTop: target.offset().top - 100
        }, 1000);
    }
});

// Print functionality
$(document).on('click', '.print-btn', function(e) {
    e.preventDefault();
    window.print();
});

// Export functionality
$(document).on('click', '.export-btn', function(e) {
    e.preventDefault();
    const format = $(this).data('format');
    const url = $(this).data('url');
    
    showLoading();
    window.location.href = `${url}?format=${format}`;
    setTimeout(hideLoading, 2000);
});

// Console log for debugging (remove in production)
console.log('Hotel Management System - JavaScript Loaded');