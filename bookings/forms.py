"""
Forms for booking management.
"""
from django import forms
from .models import Booking


class BookingForm(forms.ModelForm):
    """Booking form."""
    class Meta:
        model = Booking
        fields = ['check_in_date', 'check_out_date', 'num_guests', 'special_requests']
        widgets = {
            'check_in_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'check_out_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'num_guests': forms.NumberInput(attrs={'class': 'form-control', 'min': '1'}),
            'special_requests': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Any special requests?'}),
        }