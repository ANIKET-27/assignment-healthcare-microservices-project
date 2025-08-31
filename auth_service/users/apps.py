from django.apps import AppConfig
import atexit

class UsersConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'users'

    def ready(self):
        # We have removed the unreliable 'if os.environ.get('RUN_MAIN'):' check.
        # This code will now run reliably when the server is started
        # with the --noreload flag.
        from auth_project.consul_utils import register_service, deregister_service
        register_service()
        # atexit ensures the deregister function is called when the server shuts down
        atexit.register(deregister_service)