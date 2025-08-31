from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import MappingViewSet

router = DefaultRouter()
router.register(r'mappings', MappingViewSet, basename='mapping')

# The router URLs are included, and the custom action is handled by the ViewSet's decorators.
urlpatterns = [
    path('', include(router.urls)),
]
