from django.contrib import admin
from .models import Setting, SettingHistory

admin.site.register(Setting)
admin.site.register(SettingHistory)