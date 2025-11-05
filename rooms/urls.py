"""
URL patterns for rooms app.
"""
from django.urls import path
from . import views

app_name = 'rooms'

urlpatterns = [
    path('', views.room_list_view, name='list'),
    path('<str:room_number>/', views.room_detail_view, name='detail'),
    path('<str:room_number>/review/', views.add_review, name='add_review'),
    path('api/check-availability/', views.check_availability, name='check_availability'),
]