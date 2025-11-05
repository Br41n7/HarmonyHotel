"""
Serializers for payments API.
"""
from rest_framework import serializers
from .models import Payment, PaymentLog, Refund
from bookings.serializers import BookingSerializer


class PaymentLogSerializer(serializers.ModelSerializer):
    """Payment log serializer."""
    class Meta:
        model = PaymentLog
        fields = ['id', 'action', 'status', 'message', 'created_at']


class PaymentSerializer(serializers.ModelSerializer):
    """Payment serializer."""
    booking = BookingSerializer(read_only=True)
    logs = PaymentLogSerializer(many=True, read_only=True)
    
    class Meta:
        model = Payment
        fields = [
            'id', 'reference', 'booking', 'user', 'amount', 'payment_method',
            'status', 'paystack_reference', 'paid_at', 'logs', 'created_at', 'updated_at'
        ]
        read_only_fields = ['reference', 'user', 'status', 'paystack_reference', 'paid_at']


class RefundSerializer(serializers.ModelSerializer):
    """Refund serializer."""
    class Meta:
        model = Refund
        fields = ['id', 'payment', 'amount', 'reason', 'status', 'processed_by', 'processed_at', 'created_at']
        read_only_fields = ['status', 'processed_by', 'processed_at']