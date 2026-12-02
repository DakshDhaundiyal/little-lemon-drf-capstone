from datetime import timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.utils import timezone
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Booking, MenuItem

User = get_user_model()


class LittleLemonAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username="reviewer",
            email="reviewer@example.com",
            password="StrongPassword123!",
        )
        self.menu_item = MenuItem.objects.create(
            title="Greek salad",
            description="Fresh vegetables and feta.",
            price=Decimal("12.50"),
            inventory=20,
            category="Salads",
        )

    def test_homepage_serves_html(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertContains(response, "Little Lemon")

    def test_menu_list_is_public(self):
        response = self.client.get("/api/menu/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["count"], 1)
        self.assertEqual(response.data["results"][0]["title"], "Greek salad")

    def test_menu_detail_and_restaurant_alias(self):
        response = self.client.get(f"/api/menu/{self.menu_item.pk}/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["price"], "12.50")
        alias_response = self.client.get("/restaurant/menu/")
        self.assertEqual(alias_response.status_code, status.HTTP_200_OK)

    def test_anonymous_user_cannot_create_menu_item(self):
        response = self.client.post(
            "/api/menu/",
            {"title": "Pasta", "price": "15.00", "inventory": 8},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_authenticated_user_can_create_update_and_delete_menu_item(self):
        self.client.force_authenticate(user=self.user)
        payload = {
            "title": "Lemon cake",
            "description": "House-made dessert.",
            "price": "7.25",
            "inventory": 6,
            "category": "Dessert",
        }
        created = self.client.post("/api/menu/", payload, format="json")
        self.assertEqual(created.status_code, status.HTTP_201_CREATED)
        item_id = created.data["id"]

        replacement = {**payload, "inventory": 10}
        updated = self.client.put(f"/api/menu/{item_id}/", replacement, format="json")
        self.assertEqual(updated.status_code, status.HTTP_200_OK)
        self.assertEqual(updated.data["inventory"], 10)

        deleted = self.client.delete(f"/api/menu/{item_id}/")
        self.assertEqual(deleted.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(MenuItem.objects.filter(pk=item_id).exists())

    def test_booking_requires_authentication(self):
        response = self.client.get("/api/bookings/")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_authenticated_user_can_create_update_and_delete_booking(self):
        self.client.force_authenticate(user=self.user)
        payload = {
            "name": "Alex Morgan",
            "no_of_guests": 4,
            "booking_date": (timezone.now() + timedelta(days=2)).isoformat(),
            "notes": "Window table",
        }
        created = self.client.post("/api/bookings/", payload, format="json")
        self.assertEqual(created.status_code, status.HTTP_201_CREATED)
        self.assertEqual(created.data["user"], self.user.pk)
        booking_id = created.data["id"]

        listed = self.client.get("/api/bookings/")
        self.assertEqual(listed.status_code, status.HTTP_200_OK)
        self.assertEqual(listed.data["count"], 1)

        updated_payload = {**payload, "no_of_guests": 5}
        updated = self.client.put(
            f"/api/bookings/{booking_id}/",
            updated_payload,
            format="json",
        )
        self.assertEqual(updated.status_code, status.HTTP_200_OK)
        self.assertEqual(updated.data["no_of_guests"], 5)

        deleted = self.client.delete(f"/api/bookings/{booking_id}/")
        self.assertEqual(deleted.status_code, status.HTTP_204_NO_CONTENT)
        self.assertFalse(Booking.objects.filter(pk=booking_id).exists())

    def test_users_cannot_see_another_users_bookings(self):
        other_user = User.objects.create_user(
            username="other",
            password="OtherStrongPassword123!",
        )
        booking = Booking.objects.create(
            name="Private booking",
            no_of_guests=2,
            booking_date=timezone.now() + timedelta(days=3),
            user=self.user,
        )
        self.client.force_authenticate(user=other_user)
        response = self.client.get(f"/api/bookings/{booking.pk}/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_registration_creates_user_and_token(self):
        response = self.client.post(
            "/api/register/",
            {
                "username": "new_guest",
                "email": "new@example.com",
                "password": "P!neappleSaffron2026Lime",
            },
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn("token", response.data)
        self.assertTrue(User.objects.filter(username="new_guest").exists())

    def test_token_endpoint_returns_authentication_token(self):
        response = self.client.post(
            "/api/token/",
            {"username": "reviewer", "password": "StrongPassword123!"},
            format="json",
        )
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("token", response.data)

    def test_user_profile_requires_authentication(self):
        response = self.client.get("/api/me/")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
        self.client.force_authenticate(user=self.user)
        response = self.client.get("/api/me/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["username"], "reviewer")
