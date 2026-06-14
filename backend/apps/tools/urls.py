from rest_framework.routers import DefaultRouter

from .views import CategoryViewSet, TagViewSet, ToolViewSet

router = DefaultRouter()
router.register("tools", ToolViewSet, basename="tool")
router.register("categories", CategoryViewSet, basename="category")
router.register("tags", TagViewSet, basename="tag")

urlpatterns = router.urls
