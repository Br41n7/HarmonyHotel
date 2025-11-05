"""
API views for rooms.
"""
from rest_framework import viewsets, filters, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from django_filters.rest_framework import DjangoFilterBackend
from .models import RoomCategory, Room, Review
from .serializers import RoomCategorySerializer, RoomSerializer, ReviewSerializer


class RoomCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    """Room category API viewset."""
    queryset = RoomCategory.objects.filter(is_active=True)
    serializer_class = RoomCategorySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'description']
    ordering_fields = ['name', 'base_price', 'created_at']


class RoomViewSet(viewsets.ReadOnlyModelViewSet):
    """Room API viewset."""
    queryset = Room.objects.filter(is_active=True).select_related('category').prefetch_related('images')
    serializer_class = RoomSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'category', 'floor']
    search_fields = ['room_number', 'description', 'category__name']
    ordering_fields = ['room_number', 'floor', 'created_at']
    
    @action(detail=True, methods=['get'])
    def availability(self, request, pk=None):
        """Check room availability."""
        room = self.get_object()
        check_in = request.query_params.get('check_in')
        check_out = request.query_params.get('check_out')
        
        if not check_in or not check_out:
            return Response(
                {'error': 'check_in and check_out dates are required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        from bookings.models import Booking
        from datetime import datetime
        
        try:
            check_in_date = datetime.strptime(check_in, '%Y-%m-%d').date()
            check_out_date = datetime.strptime(check_out, '%Y-%m-%d').date()
            
            conflicting_bookings = Booking.objects.filter(
                room=room,
                status__in=['confirmed', 'checked_in'],
                check_in_date__lt=check_out_date,
                check_out_date__gt=check_in_date
            )
            
            available = not conflicting_bookings.exists()
            
            return Response({
                'available': available,
                'room_number': room.room_number,
                'price_per_night': room.category.base_price,
                'check_in': check_in,
                'check_out': check_out
            })
        
        except ValueError:
            return Response(
                {'error': 'Invalid date format. Use YYYY-MM-DD'},
                status=status.HTTP_400_BAD_REQUEST
            )


class ReviewViewSet(viewsets.ModelViewSet):
    """Review API viewset."""
    queryset = Review.objects.filter(is_approved=True)
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['room', 'rating']
    ordering_fields = ['rating', 'created_at']
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)