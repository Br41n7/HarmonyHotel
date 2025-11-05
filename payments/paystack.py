"""
Paystack payment gateway integration.
"""
import requests
import logging
from django.conf import settings
from decimal import Decimal

logger = logging.getLogger(__name__)


class PaystackAPI:
    """
    Paystack API wrapper for payment processing.
    """
    BASE_URL = "https://api.paystack.co"
    
    def __init__(self):
        self.secret_key = settings.PAYSTACK_SECRET_KEY
        self.public_key = settings.PAYSTACK_PUBLIC_KEY
        self.headers = {
            'Authorization': f'Bearer {self.secret_key}',
            'Content-Type': 'application/json',
        }
    
    def initialize_transaction(self, email, amount, reference, callback_url=None, metadata=None):
        """
        Initialize a payment transaction.
        
        Args:
            email: Customer email
            amount: Amount in kobo (multiply by 100)
            reference: Unique transaction reference
            callback_url: URL to redirect after payment
            metadata: Additional transaction metadata
        
        Returns:
            dict: Response data from Paystack
        """
        url = f"{self.BASE_URL}/transaction/initialize"
        
        # Convert amount to kobo (Paystack uses kobo)
        amount_in_kobo = int(Decimal(str(amount)) * 100)
        
        payload = {
            'email': email,
            'amount': amount_in_kobo,
            'reference': reference,
            'callback_url': callback_url or settings.PAYSTACK_CALLBACK_URL,
        }
        
        if metadata:
            payload['metadata'] = metadata
        
        try:
            response = requests.post(url, json=payload, headers=self.headers, timeout=30)
            response.raise_for_status()
            data = response.json()
            
            logger.info(f"Payment initialized: {reference}")
            return {
                'success': True,
                'data': data.get('data', {}),
                'message': data.get('message', 'Transaction initialized')
            }
        except requests.exceptions.RequestException as e:
            logger.error(f"Payment initialization failed: {str(e)}")
            return {
                'success': False,
                'message': str(e),
                'data': {}
            }
    
    def verify_transaction(self, reference):
        """
        Verify a payment transaction.
        
        Args:
            reference: Transaction reference to verify
        
        Returns:
            dict: Verification response data
        """
        url = f"{self.BASE_URL}/transaction/verify/{reference}"
        
        try:
            response = requests.get(url, headers=self.headers, timeout=30)
            response.raise_for_status()
            data = response.json()
            
            if data.get('status') and data.get('data', {}).get('status') == 'success':
                logger.info(f"Payment verified successfully: {reference}")
                return {
                    'success': True,
                    'data': data.get('data', {}),
                    'message': 'Payment verified successfully'
                }
            else:
                logger.warning(f"Payment verification failed: {reference}")
                return {
                    'success': False,
                    'data': data.get('data', {}),
                    'message': 'Payment verification failed'
                }
        except requests.exceptions.RequestException as e:
            logger.error(f"Payment verification error: {str(e)}")
            return {
                'success': False,
                'message': str(e),
                'data': {}
            }
    
    def list_transactions(self, per_page=50, page=1):
        """
        List all transactions.
        
        Args:
            per_page: Number of transactions per page
            page: Page number
        
        Returns:
            dict: List of transactions
        """
        url = f"{self.BASE_URL}/transaction"
        params = {
            'perPage': per_page,
            'page': page
        }
        
        try:
            response = requests.get(url, headers=self.headers, params=params, timeout=30)
            response.raise_for_status()
            data = response.json()
            
            return {
                'success': True,
                'data': data.get('data', []),
                'message': 'Transactions retrieved successfully'
            }
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to list transactions: {str(e)}")
            return {
                'success': False,
                'message': str(e),
                'data': []
            }
    
    def fetch_transaction(self, transaction_id):
        """
        Fetch a single transaction.
        
        Args:
            transaction_id: Transaction ID
        
        Returns:
            dict: Transaction data
        """
        url = f"{self.BASE_URL}/transaction/{transaction_id}"
        
        try:
            response = requests.get(url, headers=self.headers, timeout=30)
            response.raise_for_status()
            data = response.json()
            
            return {
                'success': True,
                'data': data.get('data', {}),
                'message': 'Transaction fetched successfully'
            }
        except requests.exceptions.RequestException as e:
            logger.error(f"Failed to fetch transaction: {str(e)}")
            return {
                'success': False,
                'message': str(e),
                'data': {}
            }
    
    def charge_authorization(self, email, amount, authorization_code, reference):
        """
        Charge a previously authorized card.
        
        Args:
            email: Customer email
            amount: Amount to charge
            authorization_code: Authorization code from previous transaction
            reference: Unique transaction reference
        
        Returns:
            dict: Charge response
        """
        url = f"{self.BASE_URL}/transaction/charge_authorization"
        
        amount_in_kobo = int(Decimal(str(amount)) * 100)
        
        payload = {
            'email': email,
            'amount': amount_in_kobo,
            'authorization_code': authorization_code,
            'reference': reference,
        }
        
        try:
            response = requests.post(url, json=payload, headers=self.headers, timeout=30)
            response.raise_for_status()
            data = response.json()
            
            return {
                'success': True,
                'data': data.get('data', {}),
                'message': data.get('message', 'Charge successful')
            }
        except requests.exceptions.RequestException as e:
            logger.error(f"Charge authorization failed: {str(e)}")
            return {
                'success': False,
                'message': str(e),
                'data': {}
            }