import consul
import os
import uuid
import logging

logger = logging.getLogger(__name__)

def get_service_id():
    return f"{os.getenv('SERVICE_NAME')}-{uuid.uuid4()}"

SERVICE_ID = get_service_id()

def register_service():
    consul_host = os.getenv('CONSUL_HOST')
    consul_port = int(os.getenv('CONSUL_PORT'))
    service_name = os.getenv('SERVICE_NAME')
    service_port = int(os.getenv('SERVICE_PORT'))

    if not all([consul_host, consul_port, service_name, service_port]):
        logger.error("Consul configuration is missing.")
        return

    c = consul.Consul(host=consul_host, port=consul_port)
    health_check_url = f"http://localhost:{service_port}/api/health"

    try:
        c.agent.service.register(
            name=service_name,
            service_id=SERVICE_ID,
            address="127.0.0.1",
            port=service_port,
            check={"http": health_check_url, "interval": "10s", "timeout": "5s",  "deregister_critical_service_after": "30s"}
        )
        logger.info(f"Service '{service_name}' registered with Consul (ID: {SERVICE_ID}).")
    except Exception as e:
        logger.error(f"Failed to register service with Consul: {e}")

def deregister_service():
    try:
        consul_host = os.getenv('CONSUL_HOST')
        consul_port = int(os.getenv('CONSUL_PORT'))
        c = consul.Consul(host=consul_host, port=consul_port)
        c.agent.service.deregister(service_id=SERVICE_ID)
        logger.info(f"Service '{SERVICE_ID}' deregistered from Consul.")
    except Exception as e:
        logger.error(f"Failed to deregister service from Consul: {e}")
