from rest_framework import viewsets
from .models import Setting, SettingHistory
from .serializers import SettingSerializer, SettingHistorySerializer


class SettingViewSet(viewsets.ModelViewSet):
    queryset = Setting.objects.all().order_by('key')
    serializer_class = SettingSerializer
    lookup_field = 'key'

    def perform_create(self, serializer):
        setting = serializer.save()
        SettingHistory.objects.create(
            key=setting.key,
            action='created',
            new_value=setting.value,
        )

    def perform_update(self, serializer):
        old_value = serializer.instance.value
        setting = serializer.save()
        SettingHistory.objects.create(
            key=setting.key,
            action='updated',
            old_value=old_value,
            new_value=setting.value,
        )

    def perform_destroy(self, instance):
        SettingHistory.objects.create(
            key=instance.key,
            action='deleted',
            old_value=instance.value,
        )
        instance.delete()


class SettingHistoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = SettingHistory.objects.all()
    serializer_class = SettingHistorySerializer