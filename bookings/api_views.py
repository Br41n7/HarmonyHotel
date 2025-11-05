"""
API views for bookings.
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from django.utils import timezone
from .models import Booking, BookingHistory
from .serializers import BookingSerializer
from rooms.models import Room


class BookingViewSet(viewsets.ModelViewSet):
    """Booking API viewset."""
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['status', 'is_paid']
    
    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user).select_related('room', 'room__category')
    
    def perform_create(self, serializer):
        room = Room.objects.get(id=serializer.validated_data['room_id'])
        
        # Calculate total price
        check_in = serializer.validated_data['check_in_date']
        check_out = serializer.validated_data['check_out_date']
        num_nights = (check_out - check_in).days
        total_price = room.category.base_price * num_nights
        
        # Check availability
        conflicting_bookings = Booking.objects.filter(
            room=room,
            status__in=['confirmed', 'checked_in'],
            check_in_date__lt=check_out,
            check_out_date__gt=check_in
        )
        
        if conflicting_bookings.exists():
            raise serializers.ValidationError("Room is not available for selected dates.")
        
        booking = serializer.save(
            user=self.request.user,
            room=room,
            total_price=total_price
        )
        
        # Create booking history
        BookingHistory.objects.create(
            booking=booking,
            status='pending',
            notes='Booking created via API',
            changed_by=self.request.user
        )
    
    @action(detail=True, methods=['post'])
    def cancel(self, request, pk=None):
        """Cancel a booking."""
        booking = self.get_object()
        
        if not booking.can_cancel():
            return Response(
                {'error': 'This booking cannot be cancelled'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        booking.status = 'cancelled'
        booking.save()
        
        BookingHistory.objects.create(
            booking=booking,
            status='cancelled',
            notes='Booking cancelled via API',
            changed_by=request.user
        )
        
        return Response({'message': 'Booking cancelled successfully'})