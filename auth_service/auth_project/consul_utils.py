import consul
import os
import uuid
import logging

logger = logging.getLogger(__name__)

def get_service_id():
    """Generate a unique ID for this instance of the service."""
    return f"{os.getenv('SERVICE_NAME')}-{uuid.uuid4()}"

SERVICE_ID = get_service_id()

def register_service():
    """
    Registers the service with Consul. This function is called on Django startup.
    """
    consul_host = os.getenv('CONSUL_HOST')
    consul_port = int(os.getenv('CONSUL_PORT'))
    service_name = os.getenv('SERVICE_NAME')
    service_port = int(os.getenv('SERVICE_PORT'))

    if not all([consul_host, consul_port, service_name, service_port]):
        logger.error("Consul configuration is missing in environment variables.")
        return

    c = consul.Consul(host=consul_host, port=consul_port)

    # --- THIS IS THE FIX FOR LINUX ---
    # Replace '172.17.0.1' with the IP address from the 'ip addr show docker0' command.
    service_address = '172.17.0.1' 
    
    health_check_url = f"http://{service_address}:{service_port}/api/health"

    try:
        c.agent.service.register(
            name=service_name,
            service_id=SERVICE_ID,
            address=service_address,
            port=service_port,
            check={
                "http": health_check_url,
                "interval": "10s",
                "timeout": "5s",
                "deregister_critical_service_after": "90s",
            }
        )
        logger.info(f"Service '{service_name}' registered with Consul at {service_address}:{service_port} (ID: {SERVICE_ID}).")
    except Exception as e:
        logger.error(f"Failed to register service with Consul: {e}")

def deregister_service():
    """
    Deregisters the service from Consul. This function is called on shutdown.
    """
    try:
        consul_host = os.getenv('CONSUL_HOST')
        consul_port = int(os.getenv('CONSUL_PORT'))
        c = consul.Consul(host=consul_host, port=consul_port)
        c.agent.service.deregister(service_id=SERVICE_ID)
        logger.info(f"Service '{SERVICE_ID}' deregistered from Consul.")
    except Exception as e:
        logger.error(f"Failed to deregister service from Consul: {e}")

