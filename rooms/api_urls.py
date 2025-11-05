"""
API URL patterns for rooms.
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import RoomCategoryViewSet, RoomViewSet, ReviewViewSet

router = DefaultRouter()
router.register(r'categories', RoomCategoryViewSet, basename='category')
router.register(r'rooms', RoomViewSet, basename='room')
router.register(r'reviews', ReviewViewSet, basename='review')

urlpatterns = [
    path('', include(router.urls)),
]