from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from listings.models import Property, Review

class Command(BaseCommand):
    help = 'Populate database with sample data'

    def handle(self, *args, **options):
        # Create a sample user
        user, created = User.objects.get_or_create(username='landlord1', defaults={'email': 'landlord@example.com'})
        if created:
            user.set_password('password123')
            user.save()

        # Create sample properties
        properties_data = [
            {
                'title': 'Modern Apartment in Kahawa Wendani',
                'description': 'Spacious 2-bedroom apartment with high-speed internet, perfect for students.',
                'location': 'Kahawa_Wendani',
                'address': 'Kahawa Wendani, Nairobi',
                'price': 15000,
                'bedrooms': 2,
                'bathrooms': 1,
                'property_type': 'apartment',
                'verified': True,
                'commute_time_to_cbd': 30,
                'noise_level': 2,
            },
            {
                'title': 'Gated House in Ruiru',
                'description': 'Secure 3-bedroom house with borehole water and controlled access.',
                'location': 'Kahawa_Sukari_Ruiru',
                'address': 'Ruiru, Kiambu',
                'price': 25000,
                'bedrooms': 3,
                'bathrooms': 2,
                'property_type': 'house',
                'verified': True,
                'commute_time_to_cbd': 45,
                'noise_level': 1,
            },
            {
                'title': 'Student Room near KU',
                'description': 'Affordable room for students, close to Kenyatta University gates.',
                'location': 'KM_KU',
                'address': 'KM, Thika Road',
                'price': 8000,
                'bedrooms': 1,
                'bathrooms': 1,
                'property_type': 'room',
                'verified': True,
                'commute_time_to_cbd': 25,
                'noise_level': 3,
            },
        ]

        for data in properties_data:
            Property.objects.get_or_create(title=data['title'], defaults={**data, 'landlord': user})

        # Create sample reviews
        property1 = Property.objects.filter(title='Modern Apartment in Kahawa Wendani').first()
        if property1:
            Review.objects.get_or_create(
                property=property1,
                user=user,
                defaults={'rating': 5, 'comment': 'Great place, highly recommended!'}
            )

        self.stdout.write(self.style.SUCCESS('Successfully populated database with sample data'))