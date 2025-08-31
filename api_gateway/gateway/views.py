import requests
from django.http import HttpResponse, JsonResponse
from django.views import View
from .consul_client import get_service_url
import logging

logger = logging.getLogger(__name__)

class ProxyView(View):
    def dispatch(self, request, *args, **kwargs):
        service_name, path = self.get_service_and_path(kwargs.get('path'))

        if not service_name:
            return JsonResponse({'error': 'Service not found for this path'}, status=404)

        service_url = get_service_url(service_name)
        if not service_url:
            return JsonResponse({'error': f"Service '{service_name}' is currently unavailable"}, status=503)

        # Construct the full URL to the downstream service
        full_url = f"{service_url}/api/{path}"
        
        # Prepare headers, making sure to forward the original Authorization header
        headers = {key: value for key, value in request.headers.items() if key.lower() != 'host'}
        
        # Add user_id to headers for downstream services if it exists
        if hasattr(request, 'user_id'):
            headers['X-User-ID'] = str(request.user_id)

        try:
            # Forward the request
            response = requests.request(
                method=request.method,
                url=full_url,
                headers=headers,
                data=request.body,
                params=request.GET,
                stream=True, # Important for handling large responses
                timeout=10 # Set a timeout
            )

            # Return the response from the downstream service to the client
            return HttpResponse(
                response.content,
                status=response.status_code,
                content_type=response.headers.get('Content-Type')
            )
        except requests.exceptions.RequestException as e:
            logger.error(f"Error proxying request to {full_url}: {e}")
            return JsonResponse({'error': 'Failed to connect to downstream service'}, status=502)

    def get_service_and_path(self, path):
        """
        Determines the target service based on the request path.
        This is our central routing logic.
        """
        path_segments = path.split('/')
        service_prefix = path_segments[0]

        routing_map = {
            'auth': 'auth_service',
            'doctors': 'doctor_service',
            'patients': 'patient_service',
            'mappings': 'mapping_service'
        }

        service_name = routing_map.get(service_prefix)
        if service_name:
            # Return the service name and the rest of the path
            return service_name, path
        
        return None, None
