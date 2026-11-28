from rest_framework import serializers
from .models import Setting, SettingHistory


class SettingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Setting
        fields = ['id', 'key', 'value', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
        validators = []

    def to_internal_value(self, data):
        data = data.copy()
        for field in ('key', 'value'):
            if field in data and isinstance(data[field], str):
                data[field] = data[field].lower()
        return super().to_internal_value(data)

    def validate_key(self, value):
        user = self.context["request"].user
        existing = Setting.objects.filter(owner=user, key=value)
        if self.instance:
            existing = existing.exclude(pk=self.instance.pk)
        if existing.exists():
            raise serializers.ValidationError("A setting with this key already exists.")
        return value


class SettingHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = SettingHistory
        fields = ['id', 'key', 'action', 'old_value', 'new_value', 'changed_at']