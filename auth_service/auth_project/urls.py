from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from users.views import HealthCheckView

urlpatterns = [
    path('admin/', admin.site.urls),
    # Delegate /api/auth/ paths to the users app's urls.py
    path('api/auth/', include('users.urls')),
    # Provide the built-in login endpoint from SimpleJWT
    path('api/auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    # Provide the endpoint to refresh an access token
    path('api/auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    # Health Check endpoint for Consul
    path('api/health', HealthCheckView.as_view(), name='health-check'),
]