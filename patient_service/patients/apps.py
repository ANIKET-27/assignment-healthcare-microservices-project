from django.apps import AppConfig
import atexit
import os

class PatientsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'patients'

    def ready(self):
        if os.environ.get('RUN_MAIN'):
            from patient_project.consul_utils import register_service, deregister_service
            register_service()
            atexit.register(deregister_service)
