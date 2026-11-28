from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Setting, SettingHistory
from .serializers import SettingSerializer, SettingHistorySerializer


class SettingViewSet(viewsets.ModelViewSet):
    serializer_class = SettingSerializer
    permission_classes = [IsAuthenticated]
    lookup_field = 'key'

    def get_queryset(self):
        return Setting.objects.filter(owner=self.request.user).order_by('key')

    def perform_create(self, serializer):
        setting = serializer.save(owner=self.request.user)
        SettingHistory.objects.create(
            owner=self.request.user,
            key=setting.key,
            action='created',
            new_value=setting.value,
        )

    def perform_update(self, serializer):
        old_value = serializer.instance.value
        setting = serializer.save()
        SettingHistory.objects.create(
            owner=self.request.user,
            key=setting.key,
            action='updated',
            old_value=old_value,
            new_value=setting.value,
        )

    def perform_destroy(self, instance):
        SettingHistory.objects.create(
            owner=self.request.user,
            key=instance.key,
            action='deleted',
            old_value=instance.value,
        )
        instance.delete()


class SettingHistoryViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = SettingHistorySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return SettingHistory.objects.filter(owner=self.request.user)