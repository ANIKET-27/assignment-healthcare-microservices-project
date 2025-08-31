from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DoctorViewSet

# The router automatically generates the URLs for the ViewSet
router = DefaultRouter()
router.register(r'doctors', DoctorViewSet, basename='doctor')

urlpatterns = [
    path('', include(router.urls)),
]
