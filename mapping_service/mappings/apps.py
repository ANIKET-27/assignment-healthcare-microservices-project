from django.apps import AppConfig
import atexit
import os
import threading

class MappingsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'mappings'

    def ready(self):
        if os.environ.get('RUN_MAIN'):
            # Handle Consul registration
            from mapping_project.consul_utils import register_service, deregister_service
            register_service()
            atexit.register(deregister_service)

            # Start the RabbitMQ consumer in a separate thread
            from . import event_consumer
            consumer_thread = threading.Thread(target=event_consumer.start_consumer)
            consumer_thread.daemon = True  # Allows main thread to exit even if this one is running
            consumer_thread.start()
