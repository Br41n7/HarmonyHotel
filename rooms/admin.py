"""
Admin configuration for rooms app.
"""
from django.contrib import admin
from .models import RoomCategory, Room, RoomImage, Review


class RoomImageInline(admin.TabularInline):
    """Inline admin for room images."""
    model = RoomImage
    extra = 1


@admin.register(RoomCategory)
class RoomCategoryAdmin(admin.ModelAdmin):
    """Room category admin."""
    list_display = ['name', 'base_price', 'max_occupancy', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['name', 'description']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    """Room admin."""
    list_display = ['room_number', 'category', 'floor', 'status', 'is_active', 'created_at']
    list_filter = ['status', 'is_active', 'category', 'floor']
    search_fields = ['room_number', 'description']
    inlines = [RoomImageInline]


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    """Review admin."""
    list_display = ['room', 'user', 'rating', 'is_approved', 'created_at']
    list_filter = ['is_approved', 'rating', 'created_at']
    search_fields = ['room__room_number', 'user__email', 'comment']
    actions = ['approve_reviews']
    
    def approve_reviews(self, request, queryset):
        """Approve selected reviews."""
        queryset.update(is_approved=True)
    approve_reviews.short_description = "Approve selected reviews"