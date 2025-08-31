from rest_framework import serializers
from .models import PatientDoctorMapping, Doctor

class MappingSerializer(serializers.ModelSerializer):
    # Make doctor_id writeable so we can pass it in the request body
    doctor_id = serializers.UUIDField(source='doctor.id')

    class Meta:
        model = PatientDoctorMapping
        fields = ['id', 'patient_id', 'doctor_id', 'user_id', 'created_at']
        read_only_fields = ['id', 'user_id', 'created_at']

    def validate_doctor_id(self, value):
        """
        Check if the doctor exists in our local cache and is active.
        """
        try:
            doctor = Doctor.objects.get(id=value)
            if not doctor.is_active:
                raise serializers.ValidationError("Cannot assign an inactive doctor.")
        except Doctor.DoesNotExist:
            raise serializers.ValidationError("Doctor with this ID does not exist.")
        return value

    def create(self, validated_data):
        doctor_id = validated_data.pop('doctor')['id']
        doctor_instance = Doctor.objects.get(id=doctor_id)
        mapping = PatientDoctorMapping.objects.create(doctor=doctor_instance, **validated_data)
        return mapping
