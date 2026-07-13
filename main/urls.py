from rest_framework.routers import DefaultRouter
from .views import StudentViewSet, GroupViewSet

router = DefaultRouter()

router.register("students", StudentViewSet)
router.register("groups", GroupViewSet)

urlpatterns = router.urls