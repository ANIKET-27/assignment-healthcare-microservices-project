from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PatientViewSet

# The router automatically generates the standard URLs for the ViewSet
router = DefaultRouter()
router.register(r'patients', PatientViewSet, basename='patient')

urlpatterns = [
    path('', include(router.urls)),
]
