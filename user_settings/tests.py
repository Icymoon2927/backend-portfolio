from rest_framework import status
from rest_framework.test import APITestCase

from .models import Setting


class SettingAPITests(APITestCase):
    def setUp(self):
        Setting.objects.create(key="name", value="icymoon")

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
        self.assertEqual(Setting.objects.count(), 1)

    def test_update_setting(self):
        payload = {"key": "name", "value": "chibest"}
        response = self.client.put("/api/settings/name/", payload, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["value"], "chibest")

    def test_delete_setting(self):
        response = self.client.delete("/api/settings/name/")
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Setting.objects.count(), 0)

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