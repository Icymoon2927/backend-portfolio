from rest_framework.routers import DefaultRouter
from .views import SettingViewSet, SettingHistoryViewSet

router = DefaultRouter()
router.register('settings', SettingViewSet, basename='setting')
router.register('history', SettingHistoryViewSet, basename='history')

urlpatterns = router.urls