from rest_framework import serializers
from .models import Setting, SettingHistory


class SettingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Setting
        fields = ['id', 'key', 'value', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']

    def to_internal_value(self, data):
        data = data.copy()
        for field in ('key', 'value'):
            if field in data and isinstance(data[field], str):
                data[field] = data[field].lower()
        return super().to_internal_value(data)


class SettingHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = SettingHistory
        fields = ['id', 'key', 'action', 'old_value', 'new_value', 'changed_at']