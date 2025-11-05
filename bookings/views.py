"""
Views for booking management.
"""
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.utils import timezone
from datetime import datetime
from .models import Booking, BookingHistory
from .forms import BookingForm
from rooms.models import Room
from payments.models import Payment


@login_required
@require_http_methods(["GET", "POST"])
def create_booking(request, room_number):
    """Create a new booking."""
    room = get_object_or_404(Room, room_number=room_number, is_active=True)
    
    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.room = room
            
            # Calculate total price
            num_nights = (booking.check_out_date - booking.check_in_date).days
            booking.total_price = room.category.base_price * num_nights
            
            # Validate dates
            if booking.check_in_date < timezone.now().date():
                messages.error(request, 'Check-in date cannot be in the past.')
                return render(request, 'bookings/create.html', {'form': form, 'room': room})
            
            if booking.check_out_date <= booking.check_in_date:
                messages.error(request, 'Check-out date must be after check-in date.')
                return render(request, 'bookings/create.html', {'form': form, 'room': room})
            
            # Check availability
            conflicting_bookings = Booking.objects.filter(
                room=room,
                status__in=['confirmed', 'checked_in'],
                check_in_date__lt=booking.check_out_date,
                check_out_date__gt=booking.check_in_date
            )
            
            if conflicting_bookings.exists():
                messages.error(request, 'Room is not available for selected dates.')
                return render(request, 'bookings/create.html', {'form': form, 'room': room})
            
            booking.save()
            
            # Create booking history
            BookingHistory.objects.create(
                booking=booking,
                status='pending',
                notes='Booking created',
                changed_by=request.user
            )
            
            messages.success(request, 'Booking created successfully! Please proceed to payment.')
            return redirect('payments:initiate', booking_number=booking.booking_number)
    else:
        form = BookingForm()
    
    return render(request, 'bookings/create.html', {'form': form, 'room': room})


@login_required
def booking_detail(request, booking_number):
    """View booking details."""
    booking = get_object_or_404(Booking, booking_number=booking_number, user=request.user)
    return render(request, 'bookings/detail.html', {'booking': booking})


@login_required
def my_bookings(request):
    """List user's bookings."""
    bookings = Booking.objects.filter(user=request.user).select_related('room', 'room__category').order_by('-created_at')
    return render(request, 'bookings/my_bookings.html', {'bookings': bookings})


@login_required
@require_http_methods(["POST"])
def cancel_booking(request, booking_number):
    """Cancel a booking."""
    booking = get_object_or_404(Booking, booking_number=booking_number, user=request.user)
    
    if not booking.can_cancel():
        messages.error(request, 'This booking cannot be cancelled.')
        return redirect('bookings:detail', booking_number=booking_number)
    
    booking.status = 'cancelled'
    booking.save()
    
    # Create booking history
    BookingHistory.objects.create(
        booking=booking,
        status='cancelled',
        notes='Booking cancelled by user',
        changed_by=request.user
    )
    
    messages.success(request, 'Booking cancelled successfully.')
    return redirect('bookings:my_bookings')


@login_required
def calculate_price(request):
    """AJAX endpoint to calculate booking price."""
    room_id = request.GET.get('room_id')
    check_in = request.GET.get('check_in')
    check_out = request.GET.get('check_out')
    
    if not all([room_id, check_in, check_out]):
        return JsonResponse({'success': False, 'message': 'Missing parameters'})
    
    try:
        room = Room.objects.get(id=room_id)
        check_in_date = datetime.strptime(check_in, '%Y-%m-%d').date()
        check_out_date = datetime.strptime(check_out, '%Y-%m-%d').date()
        
        num_nights = (check_out_date - check_in_date).days
        total_price = float(room.category.base_price) * num_nights
        
        return JsonResponse({
            'success': True,
            'num_nights': num_nights,
            'price_per_night': float(room.category.base_price),
            'total_price': total_price
        })
    except Exception as e:
        return JsonResponse({'success': False, 'message': str(e)})