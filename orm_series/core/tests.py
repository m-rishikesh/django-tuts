from django.test import TestCase
from core.models import Restaurant
# Create your tests here.

class RestaurantTest(TestCase):
    def test_restro_name(self):
        restro = Restaurant(name='test')
        self.assertEqual(restro.restro_name,'test')
        restro.nickname = 'asfdsf'
        self.assertEqual(restro.restro_name,'asfdsf')