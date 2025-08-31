from django.contrib import admin
from django.urls import path
from gateway.views import ProxyView

urlpatterns = [
    path('admin/', admin.site.urls),
    # This regex catches any path starting with 'api/' and passes it to the ProxyView
    path('api/<path:path>', ProxyView.as_view(), name='proxy'),
]