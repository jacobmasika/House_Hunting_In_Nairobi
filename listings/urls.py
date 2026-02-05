from django.urls import path
from .views import PropertyListCreateView, PropertyDetailView, ReviewListCreateView, ReviewDetailView, home, property_detail

urlpatterns = [
    path('', home, name='home'),
    path('property/<int:pk>/', property_detail, name='property-detail'),
    path('properties/', PropertyListCreateView.as_view(), name='property-list-create'),
    path('properties/<int:pk>/', PropertyDetailView.as_view(), name='property-detail'),
    path('reviews/', ReviewListCreateView.as_view(), name='review-list-create'),
    path('reviews/<int:pk>/', ReviewDetailView.as_view(), name='review-detail'),
]