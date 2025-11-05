"""
Views for payment processing with Paystack.
"""
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from django.conf import settings
import json
import logging
from .models import Payment, PaymentLog
from .paystack import PaystackAPI
from bookings.models import Booking

logger = logging.getLogger(__name__)


@login_required
def initiate_payment(request, booking_number):
    """Initiate payment for a booking."""
    booking = get_object_or_404(Booking, booking_number=booking_number, user=request.user)
    
    if booking.is_paid:
        messages.info(request, 'This booking has already been paid.')
        return redirect('bookings:detail', booking_number=booking_number)
    
    # Create or get existing payment
    payment, created = Payment.objects.get_or_create(
        booking=booking,
        user=request.user,
        defaults={
            'amount': booking.total_price,
            'payment_method': 'paystack'
        }
    )
    
    # Initialize Paystack transaction
    paystack = PaystackAPI()
    callback_url = request.build_absolute_uri(f'/payments/verify/{payment.reference}/')
    
    result = paystack.initialize_transaction(
        email=request.user.email,
        amount=payment.amount,
        reference=payment.reference,
        callback_url=callback_url,
        metadata={
            'booking_number': booking.booking_number,
            'user_id': request.user.id,
            'user_email': request.user.email,
        }
    )
    
    # Log the transaction
    PaymentLog.objects.create(
        payment=payment,
        action='initialize',
        status='success' if result['success'] else 'failed',
        message=result['message'],
        request_data={'email': request.user.email, 'amount': float(payment.amount)},
        response_data=result['data']
    )
    
    if result['success']:
        payment.paystack_reference = result['data'].get('reference', '')
        payment.paystack_access_code = result['data'].get('access_code', '')
        payment.status = 'processing'
        payment.save()
        
        # Redirect to Paystack payment page
        authorization_url = result['data'].get('authorization_url')
        return redirect(authorization_url)
    else:
        messages.error(request, f'Payment initialization failed: {result["message"]}')
        return redirect('bookings:detail', booking_number=booking_number)


@login_required
def verify_payment(request, reference):
    """Verify payment after Paystack callback."""
    payment = get_object_or_404(Payment, reference=reference, user=request.user)
    
    # Verify with Paystack
    paystack = PaystackAPI()
    result = paystack.verify_transaction(payment.paystack_reference or reference)
    
    # Log the verification
    PaymentLog.objects.create(
        payment=payment,
        action='verify',
        status='success' if result['success'] else 'failed',
        message=result['message'],
        response_data=result['data']
    )
    
    if result['success']:
        payment.mark_as_paid()
        messages.success(request, 'Payment successful! Your booking is confirmed.')
        return redirect('bookings:detail', booking_number=payment.booking.booking_number)
    else:
        payment.mark_as_failed()
        messages.error(request, f'Payment verification failed: {result["message"]}')
        return redirect('bookings:detail', booking_number=payment.booking.booking_number)


@csrf_exempt
@require_http_methods(["POST"])
def paystack_webhook(request):
    """Handle Paystack webhook notifications."""
    try:
        payload = json.loads(request.body)
        event = payload.get('event')
        data = payload.get('data', {})
        
        logger.info(f"Paystack webhook received: {event}")
        
        if event == 'charge.success':
            reference = data.get('reference')
            
            try:
                payment = Payment.objects.get(paystack_reference=reference)
                
                if payment.status != 'success':
                    payment.mark_as_paid()
                    
                    # Log webhook
                    PaymentLog.objects.create(
                        payment=payment,
                        action='webhook_charge_success',
                        status='success',
                        message='Payment confirmed via webhook',
                        response_data=data
                    )
                    
                    logger.info(f"Payment {reference} marked as paid via webhook")
            
            except Payment.DoesNotExist:
                logger.warning(f"Payment not found for reference: {reference}")
        
        return JsonResponse({'status': 'success'})
    
    except Exception as e:
        logger.error(f"Webhook error: {str(e)}")
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@login_required
def payment_history(request):
    """View user's payment history."""
    payments = Payment.objects.filter(user=request.user).select_related('booking', 'booking__room').order_by('-created_at')
    return render(request, 'payments/history.html', {'payments': payments})


@login_required
def payment_detail(request, reference):
    """View payment details."""
    payment = get_object_or_404(Payment, reference=reference, user=request.user)
    return render(request, 'payments/detail.html', {'payment': payment})