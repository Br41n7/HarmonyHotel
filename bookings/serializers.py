"""
Serializers for bookings API.
"""
from rest_framework import serializers
from .models import Booking, BookingGuest, BookingHistory
from rooms.serializers import RoomSerializer


class BookingGuestSerializer(serializers.ModelSerializer):
    """Booking guest serializer."""
    class Meta:
        model = BookingGuest
        fields = ['id', 'first_name', 'last_name', 'email', 'phone', 'id_number']


class BookingHistorySerializer(serializers.ModelSerializer):
    """Booking history serializer."""
    changed_by_name = serializers.CharField(source='changed_by.full_name', read_only=True)
    
    class Meta:
        model = BookingHistory
        fields = ['id', 'status', 'notes', 'changed_by', 'changed_by_name', 'created_at']


class BookingSerializer(serializers.ModelSerializer):
    """Booking serializer."""
    room = RoomSerializer(read_only=True)
    room_id = serializers.IntegerField(write_only=True)
    guests = BookingGuestSerializer(many=True, read_only=True)
    history = BookingHistorySerializer(many=True, read_only=True)
    num_nights = serializers.IntegerField(read_only=True)
    
    class Meta:
        model = Booking
        fields = [
            'id', 'booking_number', 'user', 'room', 'room_id', 'check_in_date', 'check_out_date',
            'num_guests', 'total_price', 'status', 'special_requests', 'is_paid',
            'guests', 'history', 'num_nights', 'created_at', 'updated_at'
        ]
        read_only_fields = ['booking_number', 'user', 'total_price', 'status', 'is_paid']
    
    def validate(self, data):
        if data['check_out_date'] <= data['check_in_date']:
            raise serializers.ValidationError("Check-out date must be after check-in date.")
        return data