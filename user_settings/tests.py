from django.contrib.auth.models import User
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Setting


class SettingAPITests(APITestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="icymoon", password="testpass123")
        self.other = User.objects.create_user(username="other", password="testpass123")
        self.client.force_authenticate(user=self.user)
        Setting.objects.create(owner=self.user, key="name", value="icymoon")

    def test_list_settings(self):
        response = self.client.get("/api/settings/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_add_setting_is_lowercased(self):
        payload = {"key": "Career", "value": "Backend"}
        response = self.client.post("/api/settings/", payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(response.data["key"], "career")
        self.assertEqual(response.data["value"], "backend")

    def test_duplicate_key_is_rejected(self):
        payload = {"key": "NAME", "value": "someone"}
        response = self.client.post("/api/settings/", payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Setting.objects.filter(owner=self.user).count(), 1)

    def test_update_setting(self):
        payload = {"key": "name", "value": "Chibest"}
        response = self.client.put("/api/settings/name/", payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["value"], "chibest")

    def test_delete_setting(self):
        response = self.client.delete("/api/settings/name/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Setting.objects.filter(owner=self.user).count(), 0)

    def test_missing_setting_returns_404(self):
        response = self.client.get("/api/settings/doesnotexist/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_history_records_changes(self):
        self.client.post("/api/settings/", {"key": "career", "value": "backend"}, format="json")
        self.client.put("/api/settings/career/", {"key": "career", "value": "engineer"}, format="json")
        self.client.delete("/api/settings/career/")

        response = self.client.get("/api/history/")
        actions = [entry["action"] for entry in response.data]
        self.assertEqual(actions, ["deleted", "updated", "created"])

    def test_anonymous_user_is_blocked(self):
        self.client.force_authenticate(user=None)
        response = self.client.get("/api/settings/")
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_users_cannot_see_each_others_settings(self):
        Setting.objects.create(owner=self.other, key="secret", value="hidden")
        response = self.client.get("/api/settings/")
        keys = [item["key"] for item in response.data]
        self.assertEqual(keys, ["name"])
        response = self.client.get("/api/settings/secret/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_users_cannot_delete_each_others_settings(self):
        Setting.objects.create(owner=self.other, key="secret", value="hidden")
        response = self.client.delete("/api/settings/secret/")
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(Setting.objects.filter(owner=self.other).count(), 1)

    def test_two_users_can_use_the_same_key(self):
        Setting.objects.create(owner=self.other, key="name", value="someone")
        response = self.client.get("/api/settings/name/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["value"], "icymoon")