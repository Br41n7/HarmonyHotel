"""
Admin configuration for payments app.
"""
from django.contrib import admin
from .models import Payment, PaymentLog, Refund


class PaymentLogInline(admin.TabularInline):
    """Inline admin for payment logs."""
    model = PaymentLog
    extra = 0
    readonly_fields = ['action', 'status', 'message', 'created_at']


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    """Payment admin."""
    list_display = ['reference', 'booking', 'user', 'amount', 'payment_method', 'status', 'paid_at', 'created_at']
    list_filter = ['status', 'payment_method', 'created_at', 'paid_at']
    search_fields = ['reference', 'paystack_reference', 'user__email', 'booking__booking_number']
    readonly_fields = ['reference', 'paystack_reference', 'paystack_access_code', 'paid_at', 'created_at', 'updated_at']
    inlines = [PaymentLogInline]


@admin.register(Refund)
class RefundAdmin(admin.ModelAdmin):
    """Refund admin."""
    list_display = ['payment', 'amount', 'status', 'processed_by', 'processed_at', 'created_at']
    list_filter = ['status', 'created_at', 'processed_at']
    search_fields = ['payment__reference', 'reason']
    readonly_fields = ['created_at']