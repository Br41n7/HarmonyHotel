"""
Booking models for reservation management.
"""
from django.db import models
from django.core.validators import MinValueValidator
from django.utils import timezone
from datetime import timedelta


class Booking(models.Model):
    """
    Main booking model for room reservations.
    """
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('checked_in', 'Checked In'),
        ('checked_out', 'Checked Out'),
        ('cancelled', 'Cancelled'),
    )
    
    booking_number = models.CharField(max_length=20, unique=True, editable=False)
    user = models.ForeignKey('accounts.User', on_delete=models.CASCADE, related_name='bookings')
    room = models.ForeignKey('rooms.Room', on_delete=models.PROTECT, related_name='bookings')
    check_in_date = models.DateField()
    check_out_date = models.DateField()
    num_guests = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    total_price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    special_requests = models.TextField(blank=True)
    is_paid = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'bookings'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['booking_number']),
            models.Index(fields=['user', 'status']),
            models.Index(fields=['check_in_date', 'check_out_date']),
        ]
    
    def save(self, *args, **kwargs):
        if not self.booking_number:
            # Generate unique booking number
            import uuid
            self.booking_number = f"BK{timezone.now().strftime('%Y%m%d')}{str(uuid.uuid4())[:8].upper()}"
        super().save(*args, **kwargs)
    
    def __str__(self):
        return f"Booking {self.booking_number} - {self.user.email}"
    
    @property
    def num_nights(self):
        """Calculate number of nights."""
        return (self.check_out_date - self.check_in_date).days
    
    @property
    def is_active(self):
        """Check if booking is currently active."""
        return self.status in ['confirmed', 'checked_in']
    
    def can_cancel(self):
        """Check if booking can be cancelled."""
        if self.status in ['cancelled', 'checked_out']:
            return False
        # Allow cancellation up to 24 hours before check-in
        return self.check_in_date > (timezone.now().date() + timedelta(days=1))
    
    def calculate_total_price(self):
        """Calculate total price based on room rate and nights."""
        return self.room.category.base_price * self.num_nights


class BookingGuest(models.Model):
    """
    Additional guests for a booking.
    """
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name='guests')
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    id_number = models.CharField(max_length=50, blank=True)
    
    class Meta:
        db_table = 'booking_guests'
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class BookingHistory(models.Model):
    """
    Track booking status changes.
    """
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name='history')
    status = models.CharField(max_length=20)
    notes = models.TextField(blank=True)
    changed_by = models.ForeignKey('accounts.User', on_delete=models.SET_NULL, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        db_table = 'booking_history'
        ordering = ['-created_at']
        verbose_name_plural = 'Booking Histories'
    
    def __str__(self):
        return f"{self.booking.booking_number} - {self.status}"