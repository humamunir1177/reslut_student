from rest_framework.routers import DefaultRouter
from .views import StudentViewSet, SubjectViewSet, ResultViewSet

router = DefaultRouter()
router.register("students", StudentViewSet)
router.register("subjects", SubjectViewSet)
router.register("results", ResultViewSet)

urlpatterns = router.urls