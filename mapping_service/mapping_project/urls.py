from django.contrib import admin
from django.urls import path, include
from mappings.views import HealthCheckView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/', include('mappings.urls')),
    path('api/health', HealthCheckView.as_view(), name='health-check'),
]