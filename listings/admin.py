from django.contrib import admin
from .models import Property, Review

# Customize admin site
admin.site.site_header = "TRHC Administration Portal"
admin.site.site_title = "TRHC Admin"
admin.site.index_title = "Welcome to TRHC Administration Portal"

@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ('title', 'location', 'room_type', 'price', 'verified', 'landlord', 'created_at')
    list_filter = ('location', 'property_type', 'room_type', 'verified', 'created_at')
    search_fields = ('title', 'description', 'address')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Basic Information', {'fields': ('title', 'description', 'location', 'address')}),
        ('Pricing & Details', {'fields': ('price', 'room_type', 'bedrooms', 'bathrooms', 'property_type')}),
        ('Verification', {'fields': ('verified', 'landlord')}),
        ('Amenities', {'fields': ('images', 'commute_time_to_cbd', 'noise_level')}),
        ('Timestamps', {'fields': ('created_at', 'updated_at'), 'classes': ('collapse',)}),
    )

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('property', 'user', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('property__title', 'user__username', 'comment')
    readonly_fields = ('created_at',)
