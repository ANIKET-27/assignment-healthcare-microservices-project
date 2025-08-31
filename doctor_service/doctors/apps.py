from django.apps import AppConfig
import atexit
import os

class DoctorsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'doctors'

    def ready(self):
        if os.environ.get('RUN_MAIN'):
            from doctor_project.consul_utils import register_service, deregister_service
            register_service()
            atexit.register(deregister_service)
