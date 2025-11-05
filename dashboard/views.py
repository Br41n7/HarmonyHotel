"""
Views for user dashboard.
"""
from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum, Q
from django.utils import timezone
from datetime import timedelta
from bookings.models import Booking
from payments.models import Payment
from rooms.models import Room


@login_required
def dashboard_home(request):
    """Main dashboard view."""
    user = request.user
    
    # Get user's bookings
    bookings = Booking.objects.filter(user=user).select_related('room', 'room__category')
    
    # Statistics
    total_bookings = bookings.count()
    active_bookings = bookings.filter(status__in=['confirmed', 'checked_in']).count()
    completed_bookings = bookings.filter(status='checked_out').count()
    cancelled_bookings = bookings.filter(status='cancelled').count()
    
    # Recent bookings
    recent_bookings = bookings.order_by('-created_at')[:5]
    
    # Upcoming bookings
    upcoming_bookings = bookings.filter(
        check_in_date__gte=timezone.now().date(),
        status__in=['confirmed', 'pending']
    ).order_by('check_in_date')[:5]
    
    # Payment statistics
    payments = Payment.objects.filter(user=user)
    total_spent = payments.filter(status='success').aggregate(Sum('amount'))['amount__sum'] or 0
    
    context = {
        'total_bookings': total_bookings,
        'active_bookings': active_bookings,
        'completed_bookings': completed_bookings,
        'cancelled_bookings': cancelled_bookings,
        'recent_bookings': recent_bookings,
        'upcoming_bookings': upcoming_bookings,
        'total_spent': total_spent,
    }
    
    # Staff/Admin dashboard
    if user.is_staff_member() or user.is_admin_user():
        today = timezone.now().date()
        
        # Today's check-ins and check-outs
        todays_checkins = Booking.objects.filter(check_in_date=today).count()
        todays_checkouts = Booking.objects.filter(check_out_date=today).count()
        
        # Room statistics
        total_rooms = Room.objects.filter(is_active=True).count()
        available_rooms = Room.objects.filter(status='available', is_active=True).count()
        occupied_rooms = Room.objects.filter(status='occupied', is_active=True).count()
        
        # Revenue statistics
        today_revenue = Payment.objects.filter(
            status='success',
            paid_at__date=today
        ).aggregate(Sum('amount'))['amount__sum'] or 0
        
        month_start = today.replace(day=1)
        month_revenue = Payment.objects.filter(
            status='success',
            paid_at__date__gte=month_start
        ).aggregate(Sum('amount'))['amount__sum'] or 0
        
        context.update({
            'todays_checkins': todays_checkins,
            'todays_checkouts': todays_checkouts,
            'total_rooms': total_rooms,
            'available_rooms': available_rooms,
            'occupied_rooms': occupied_rooms,
            'today_revenue': today_revenue,
            'month_revenue': month_revenue,
        })
    
    return render(request, 'dashboard/home.html', context)