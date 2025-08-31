from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.exceptions import PermissionDenied
from .models import Patient
from .serializers import PatientSerializer

class PatientViewSet(viewsets.ModelViewSet):
    serializer_class = PatientSerializer

    def get_user_id(self):
        """Helper method to get the user ID from the request header."""
        user_id = self.request.headers.get('X-User-ID')
        if not user_id:
            raise PermissionDenied("User ID not provided in request headers.")
        return int(user_id)

    def get_queryset(self):
        """
        This is the key to multi-tenancy. It filters the patient records
        to only include those belonging to the currently authenticated user.
        """
        user_id = self.get_user_id()
        return Patient.objects.filter(user_id=user_id)

    def perform_create(self, serializer):
        """
        Automatically assign the patient to the current user upon creation.
        """
        user_id = self.get_user_id()
        serializer.save(user_id=user_id)


class HealthCheckView(APIView):
    """
    A simple view for Consul health checks.
    """
    def get(self, request, *args, **kwargs):
        return Response({"status": "ok"}, status=status.HTTP_200_OK)
