from django.test import TestCase
from django.contrib.auth.models import User
from .models import Property, Review

class PropertyModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='12345')
        self.property = Property.objects.create(
            title='Test Property',
            description='A test property',
            location='Kahawa_Wendani',
            address='Test Address',
            price=10000,
            bedrooms=2,
            bathrooms=1,
            property_type='apartment',
            verified=True,
            landlord=self.user,
            commute_time_to_cbd=30,
            noise_level=2
        )

    def test_property_creation(self):
        self.assertEqual(self.property.title, 'Test Property')
        self.assertTrue(self.property.verified)

class ReviewModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='12345')
        self.property = Property.objects.create(
            title='Test Property',
            description='A test property',
            location='Kahawa_Wendani',
            address='Test Address',
            price=10000,
            bedrooms=2,
            bathrooms=1,
            property_type='apartment',
            verified=True,
            landlord=self.user,
            commute_time_to_cbd=30,
            noise_level=2
        )
        self.review = Review.objects.create(
            property=self.property,
            user=self.user,
            rating=5,
            comment='Great!'
        )

    def test_review_creation(self):
        self.assertEqual(self.review.rating, 5)
        self.assertEqual(self.review.comment, 'Great!')
