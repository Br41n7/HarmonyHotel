"""
URL patterns for payments app.
"""
from django.urls import path
from . import views

app_name = 'payments'

urlpatterns = [
    path('initiate/<str:booking_number>/', views.initiate_payment, name='initiate'),
    path('verify/<str:reference>/', views.verify_payment, name='verify'),
    path('webhook/', views.paystack_webhook, name='webhook'),
    path('history/', views.payment_history, name='history'),
    path('<str:reference>/', views.payment_detail, name='detail'),
]