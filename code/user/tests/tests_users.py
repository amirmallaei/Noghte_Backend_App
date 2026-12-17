from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse

from rest_framework.test import APIClient
from rest_framework import status


create_user_url = reverse("user:create")

def create_user(**kwargs):
    return get_user_model().objects.create(**kwargs)

class UserApiTests(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_create_valid_user_success(self):
        payload = {
                "phone_number": "989111340685",
                "password": "amitis@123"
            }
        res = self.client.post(create_user_url, payload)
        self.assertEqual(res.status_code, status.HTTP_201_CREATED)
        user = get_user_model().objects.get(phone_number=payload["phone_number"])
        self.assertTrue(user.check_password(payload['password']))
        self.assertNotEqual(user.password, payload["password"])

    