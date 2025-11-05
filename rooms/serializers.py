"""
Serializers for rooms API.
"""
from rest_framework import serializers
from .models import RoomCategory, Room, RoomImage, Review


class RoomImageSerializer(serializers.ModelSerializer):
    """Room image serializer."""
    class Meta:
        model = RoomImage
        fields = ['id', 'image', 'caption', 'is_primary', 'created_at']


class RoomCategorySerializer(serializers.ModelSerializer):
    """Room category serializer."""
    amenities_list = serializers.SerializerMethodField()
    
    class Meta:
        model = RoomCategory
        fields = ['id', 'name', 'slug', 'description', 'base_price', 'max_occupancy', 'image', 'amenities', 'amenities_list', 'is_active']
    
    def get_amenities_list(self, obj):
        return obj.get_amenities_list()


class RoomSerializer(serializers.ModelSerializer):
    """Room serializer."""
    category = RoomCategorySerializer(read_only=True)
    images = RoomImageSerializer(many=True, read_only=True)
    
    class Meta:
        model = Room
        fields = ['id', 'room_number', 'category', 'floor', 'status', 'description', 'is_active', 'images', 'created_at']


class ReviewSerializer(serializers.ModelSerializer):
    """Review serializer."""
    user_name = serializers.CharField(source='user.full_name', read_only=True)
    
    class Meta:
        model = Review
        fields = ['id', 'room', 'user', 'user_name', 'rating', 'comment', 'is_approved', 'created_at']
        read_only_fields = ['user', 'is_approved']