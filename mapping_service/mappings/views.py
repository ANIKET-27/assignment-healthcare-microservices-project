from rest_framework import viewsets, mixins, status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.exceptions import PermissionDenied
from rest_framework.decorators import action
from .models import PatientDoctorMapping
from .serializers import MappingSerializer

class MappingViewSet(
    mixins.CreateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.DestroyModelMixin,
    mixins.ListModelMixin,
    viewsets.GenericViewSet
):
    serializer_class = MappingSerializer

    def get_user_id(self):
        user_id = self.request.headers.get('X-User-ID')
        if not user_id:
            raise PermissionDenied("User ID not provided in request headers.")
        return int(user_id)

    def get_queryset(self):
        """
        Filter mappings based on the authenticated user.
        """
        user_id = self.get_user_id()
        return PatientDoctorMapping.objects.filter(user_id=user_id)

    def perform_create(self, serializer):
        user_id = self.get_user_id()
        serializer.save(user_id=user_id)

    @action(detail=False, methods=['get'], url_path='patient/(?P<patient_id>[^/.]+)')
    def by_patient(self, request, patient_id=None):
        """
        Custom action to retrieve all mappings for a specific patient.
        e.g., GET /api/mappings/patient/uuid-of-patient/
        """
        user_id = self.get_user_id()
        queryset = PatientDoctorMapping.objects.filter(user_id=user_id, patient_id=patient_id)
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)


class HealthCheckView(APIView):
    def get(self, request, *args, **kwargs):
        return Response({"status": "ok"}, status=status.HTTP_200_OK)
