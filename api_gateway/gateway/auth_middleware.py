import jwt
import os
from django.http import JsonResponse

class JWTAuthenticationMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.unprotected_paths = [
            '/api/auth/register/',
            '/api/auth/login/',
            '/api/auth/token/refresh/'
        ]

    def __call__(self, request):
        # Allow requests to unprotected paths to pass through
        if request.path_info in self.unprotected_paths:
            return self.get_response(request)

        auth_header = request.headers.get('Authorization')
        if not auth_header or not auth_header.startswith('Bearer '):
            return JsonResponse({'error': 'Authorization header is missing or invalid'}, status=401)

        token = auth_header.split(' ')[1]
        jwt_secret_key = os.getenv('JWT_SECRET_KEY')

        try:
            # Decode the token and attach the payload to the request for later use
            payload = jwt.decode(token, jwt_secret_key, algorithms=['HS256'])
            request.user_id = payload.get('user_id')
            if not request.user_id:
                return JsonResponse({'error': 'Invalid token payload'}, status=401)

        except jwt.ExpiredSignatureError:
            return JsonResponse({'error': 'Token has expired'}, status=401)
        except jwt.InvalidTokenError:
            return JsonResponse({'error': 'Invalid token'}, status=401)

        return self.get_response(request)
