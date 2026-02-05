from rest_framework import serializers
from .models import Property, Review

class ReviewSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField()

    class Meta:
        model = Review
        fields = ['id', 'user', 'rating', 'comment', 'created_at']

class PropertySerializer(serializers.ModelSerializer):
    reviews = ReviewSerializer(many=True, read_only=True)
    landlord = serializers.StringRelatedField()

    class Meta:
        model = Property
        fields = ['id', 'title', 'description', 'location', 'address', 'price', 'bedrooms', 'bathrooms', 'property_type', 'verified', 'landlord', 'images', 'commute_time_to_cbd', 'noise_level', 'reviews', 'created_at', 'updated_at']