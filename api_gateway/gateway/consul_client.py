import consul
import os
import random
import logging

logger = logging.getLogger(__name__)

def get_service_url(service_name):
    """
    Finds a healthy instance of a service using Consul.
    """
    consul_host = os.getenv('CONSUL_HOST')
    consul_port = os.getenv('CONSUL_PORT')

    if not consul_host or not consul_port:
        logger.error("Consul configuration is missing in environment variables.")
        return None

    try:
        c = consul.Consul(host=consul_host, port=int(consul_port))
        # Find healthy services with the given name
        index, services = c.health.service(service_name, passing=True)

        if not services:
            logger.warning(f"No healthy instances found for service: {service_name}")
            return None

        # Choose a random instance for basic load balancing
        service = random.choice(services)
        address = service['Service']['Address']
        port = service['Service']['Port']

        return f"http://{address}:{port}"

    except Exception as e:
        logger.error(f"Could not connect to Consul or find service '{service_name}': {e}")
        return None
