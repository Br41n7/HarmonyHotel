"""
API views for payments.
"""
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from .models import Payment
from .serializers import PaymentSerializer
from .paystack import PaystackAPI


class PaymentViewSet(viewsets.ReadOnlyModelViewSet):
    """Payment API viewset."""
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['status', 'payment_method']
    
    def get_queryset(self):
        return Payment.objects.filter(user=self.request.user).select_related('booking', 'booking__room')
    
    @action(detail=True, methods=['post'])
    def verify(self, request, pk=None):
        """Verify a payment."""
        payment = self.get_object()
        
        paystack = PaystackAPI()
        result = paystack.verify_transaction(payment.paystack_reference or payment.reference)
        
        if result['success']:
            payment.mark_as_paid()
            return Response({
                'message': 'Payment verified successfully',
                'payment': PaymentSerializer(payment).data
            })
        
        return Response(
            {'error': result['message']},
            status=status.HTTP_400_BAD_REQUEST
        )