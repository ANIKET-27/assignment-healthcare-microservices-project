
from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Doctor
from .serializers import DoctorSerializer
from .event_publisher import publish_event

class DoctorViewSet(viewsets.ModelViewSet):
    serializer_class = DoctorSerializer

    def get_queryset(self):
        """
        By default, only show active doctors.
        Allow filtering for inactive doctors via a query parameter.
        """
        queryset = Doctor.objects.all()
        include_inactive = self.request.query_params.get('include_inactive', 'false').lower()
        if include_inactive != 'true':
            queryset = queryset.filter(is_active=True)
        return queryset

    def perform_destroy(self, instance):
        """
        Perform a soft delete by setting is_active to False.
        """
        instance.is_active = False
        instance.save()
        # Publish an event that the doctor's status has changed
        publish_event('doctor.status_changed', {'id': str(instance.id), 'is_active': False})

    @action(detail=True, methods=['post'])
    def activate(self, request, pk=None):
        """
        Custom action to reactivate a doctor.
        """
        doctor = self.get_object()
        doctor.is_active = True
        doctor.save()
        # Publish an event that the doctor's status has changed
        publish_event('doctor.status_changed', {'id': str(doctor.id), 'is_active': True})
        return Response(self.get_serializer(doctor).data)


class HealthCheckView(APIView):
    """
    A simple view for Consul health checks.
    """
    def get(self, request, *args, **kwargs):
        return Response({"status": "ok"}, status=status.HTTP_200_OK)
