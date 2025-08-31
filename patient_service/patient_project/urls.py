from django.contrib import admin
from django.urls import path, include
from patients.views import HealthCheckView

urlpatterns = [
    path('admin/', admin.site.urls),
    # Delegate /api/ paths to the patients app's urls.py
    path('api/', include('patients.urls')),
    # Health Check endpoint for Consul
    path('api/health', HealthCheckView.as_view(), name='health-check'),
]