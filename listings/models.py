from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Property(models.Model):
    HUB_CHOICES = [
        ('Roysambu_Kasarani', 'Roysambu & Kasarani'),
        ('Kahawa_Sukari_Ruiru', 'Kahawa Sukari & Ruiru'),
        ('KM_KU', 'KM (KU)'),
        ('Juja_JKUAT', 'Juja (JKUAT)'),
        ('Kahawa_Wendani', 'Kahawa Wendani'),
        ('Githurai_45_44', 'Githurai (45/44)'),
        ('Kahawa_West', 'Kahawa West'),
        ('Kimbo', 'Kimbo'),
    ]

    ROOM_TYPE_CHOICES = [
        ('bedsitter', 'Bedsitter'),
        ('one_bedroom', 'One Bedroom'),
        ('two_bedroom', 'Two Bedroom'),
        ('three_bedroom', 'Three Bedroom'),
        ('four_bedroom', 'Four Bedroom'),
        ('five_bedroom', 'Five Bedroom'),
        ('studio', 'Studio'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=50, choices=HUB_CHOICES)
    address = models.CharField(max_length=300)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    room_type = models.CharField(max_length=50, choices=ROOM_TYPE_CHOICES, default='bedsitter', help_text='Select the room type')
    bedrooms = models.IntegerField()
    bathrooms = models.IntegerField()
    property_type = models.CharField(max_length=50, choices=[('apartment', 'Apartment'), ('house', 'House'), ('room', 'Room')])
    verified = models.BooleanField(default=False)
    landlord = models.ForeignKey(User, on_delete=models.CASCADE, related_name='properties')
    images = models.ImageField(upload_to='property_images/', blank=True, null=True)
    commute_time_to_cbd = models.IntegerField(help_text='Minutes to CBD')
    noise_level = models.IntegerField(choices=[(1, 'Very Quiet'), (2, 'Quiet'), (3, 'Moderate'), (4, 'Noisy'), (5, 'Very Noisy')])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class Review(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.IntegerField(choices=[(1, '1'), (2, '2'), (3, '3'), (4, '4'), (5, '5')])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Review by {self.user.username} for {self.property.title}'
