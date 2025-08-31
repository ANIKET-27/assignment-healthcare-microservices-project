import pika
import os
import json
import logging

logger = logging.getLogger(__name__)

def publish_event(routing_key, body):
    """
    Publishes an event to the 'healthcare_events' exchange in RabbitMQ.
    """
    rabbitmq_host = os.getenv('RABBITMQ_HOST', 'localhost')
    try:
        connection = pika.BlockingConnection(pika.ConnectionParameters(host=rabbitmq_host))
        channel = connection.channel()

        # Declare a topic exchange, durable so it survives server restarts
        channel.exchange_declare(exchange='healthcare_events', exchange_type='topic', durable=True)

        # Publish the message
        channel.basic_publish(
            exchange='healthcare_events',
            routing_key=routing_key,
            body=json.dumps(body),
            properties=pika.BasicProperties(
                delivery_mode=2,  # make message persistent
            ))
        connection.close()
        logger.info(f"Published event '{routing_key}' with body: {body}")
    except Exception as e:
        logger.error(f"Failed to publish event to RabbitMQ: {e}")
