"""
URL patterns for bookings app.
"""
from django.urls import path
from . import views

app_name = 'bookings'

urlpatterns = [
    path('create/<str:room_number>/', views.create_booking, name='create'),
    path('my-bookings/', views.my_bookings, name='my_bookings'),
    path('<str:booking_number>/', views.booking_detail, name='detail'),
    path('<str:booking_number>/cancel/', views.cancel_booking, name='cancel'),
    path('api/calculate-price/', views.calculate_price, name='calculate_price'),
]