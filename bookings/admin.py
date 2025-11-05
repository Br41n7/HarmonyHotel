"""
Admin configuration for bookings app.
"""
from django.contrib import admin
from .models import Booking, BookingGuest, BookingHistory


class BookingGuestInline(admin.TabularInline):
    """Inline admin for booking guests."""
    model = BookingGuest
    extra = 1


class BookingHistoryInline(admin.TabularInline):
    """Inline admin for booking history."""
    model = BookingHistory
    extra = 0
    readonly_fields = ['status', 'notes', 'changed_by', 'created_at']


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    """Booking admin."""
    list_display = ['booking_number', 'user', 'room', 'check_in_date', 'check_out_date', 'status', 'is_paid', 'created_at']
    list_filter = ['status', 'is_paid', 'check_in_date', 'created_at']
    search_fields = ['booking_number', 'user__email', 'room__room_number']
    readonly_fields = ['booking_number', 'created_at', 'updated_at']
    inlines = [BookingGuestInline, BookingHistoryInline]
    
    actions = ['confirm_bookings', 'cancel_bookings']
    
    def confirm_bookings(self, request, queryset):
        """Confirm selected bookings."""
        queryset.update(status='confirmed')
    confirm_bookings.short_description = "Confirm selected bookings"
    
    def cancel_bookings(self, request, queryset):
        """Cancel selected bookings."""
        queryset.update(status='cancelled')
    cancel_bookings.short_description = "Cancel selected bookings"