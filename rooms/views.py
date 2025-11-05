"""
Views for room management and browsing.
"""
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q, Avg
from django.core.paginator import Paginator
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from .models import Room, RoomCategory, Review
from .forms import ReviewForm


def room_list_view(request):
    """List all available rooms with filtering."""
    rooms = Room.objects.filter(is_active=True).select_related('category')
    
    # Filtering
    category_slug = request.GET.get('category')
    min_price = request.GET.get('min_price')
    max_price = request.GET.get('max_price')
    max_occupancy = request.GET.get('occupancy')
    search = request.GET.get('search')
    
    if category_slug:
        rooms = rooms.filter(category__slug=category_slug)
    
    if min_price:
        rooms = rooms.filter(category__base_price__gte=min_price)
    
    if max_price:
        rooms = rooms.filter(category__base_price__lte=max_price)
    
    if max_occupancy:
        rooms = rooms.filter(category__max_occupancy__gte=max_occupancy)
    
    if search:
        rooms = rooms.filter(
            Q(room_number__icontains=search) |
            Q(category__name__icontains=search) |
            Q(description__icontains=search)
        )
    
    # Pagination
    paginator = Paginator(rooms, 12)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    categories = RoomCategory.objects.filter(is_active=True)
    
    return render(request, 'rooms/room_list.html', {
        'page_obj': page_obj,
        'categories': categories,
    })


def room_detail_view(request, room_number):
    """Display room details."""
    room = get_object_or_404(Room, room_number=room_number, is_active=True)
    reviews = room.reviews.filter(is_approved=True).select_related('user')
    
    # Calculate average rating
    avg_rating = reviews.aggregate(Avg('rating'))['rating__avg'] or 0
    
    return render(request, 'rooms/room_detail.html', {
        'room': room,
        'reviews': reviews,
        'avg_rating': round(avg_rating, 1),
    })


@login_required
@require_http_methods(["POST"])
def add_review(request, room_number):
    """Add a review for a room."""
    room = get_object_or_404(Room, room_number=room_number)
    
    # Check if user has already reviewed
    if Review.objects.filter(room=room, user=request.user).exists():
        messages.error(request, 'You have already reviewed this room.')
        return redirect('rooms:detail', room_number=room_number)
    
    form = ReviewForm(request.POST)
    if form.is_valid():
        review = form.save(commit=False)
        review.room = room
        review.user = request.user
        review.save()
        
        messages.success(request, 'Your review has been submitted and is pending approval.')
        return redirect('rooms:detail', room_number=room_number)
    
    messages.error(request, 'Please correct the errors in your review.')
    return redirect('rooms:detail', room_number=room_number)


def check_availability(request):
    """AJAX endpoint to check room availability."""
    room_id = request.GET.get('room_id')
    check_in = request.GET.get('check_in')
    check_out = request.GET.get('check_out')
    
    if not all([room_id, check_in, check_out]):
        return JsonResponse({'available': False, 'message': 'Missing parameters'})
    
    try:
        room = Room.objects.get(id=room_id)
        
        # Check if room has any conflicting bookings
        from bookings.models import Booking
        from datetime import datetime
        
        check_in_date = datetime.strptime(check_in, '%Y-%m-%d').date()
        check_out_date = datetime.strptime(check_out, '%Y-%m-%d').date()
        
        conflicting_bookings = Booking.objects.filter(
            room=room,
            status__in=['confirmed', 'checked_in'],
            check_in_date__lt=check_out_date,
            check_out_date__gt=check_in_date
        )
        
        if conflicting_bookings.exists():
            return JsonResponse({
                'available': False,
                'message': 'Room is not available for selected dates'
            })
        
        return JsonResponse({
            'available': True,
            'message': 'Room is available',
            'price': float(room.category.base_price)
        })
    
    except Room.DoesNotExist:
        return JsonResponse({'available': False, 'message': 'Room not found'})
    except Exception as e:
        return JsonResponse({'available': False, 'message': str(e)})