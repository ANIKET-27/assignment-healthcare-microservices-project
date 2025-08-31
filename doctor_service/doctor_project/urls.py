from django.contrib import admin
from django.urls import path, include
from doctors.views import HealthCheckView

urlpatterns = [
    path('admin/', admin.site.urls),
    # Delegate /api/ paths to the doctors app's urls.py
    path('api/', include('doctors.urls')),
    # Health Check endpoint for Consul
    path('api/health', HealthCheckView.as_view(), name='health-check'),
]
