import pika
import os
import json
import logging
import time
from django.apps import apps

logger = logging.getLogger(__name__)

def callback(ch, method, properties, body):
    """
    This function is called whenever a message is received from RabbitMQ.
    """
    data = json.loads(body)
    routing_key = method.routing_key
    logger.info(f"Received event '{routing_key}' with body: {data}")

    # Ensure this runs within the Django app context
    Doctor = apps.get_model('mappings', 'Doctor')

    if routing_key == 'doctor.status_changed':
        doctor_id = data.get('id')
        is_active = data.get('is_active')

        # Update or create a local Doctor record based on the event.
        # This keeps our local cache in sync with the Doctor Service.
        Doctor.objects.update_or_create(
            id=doctor_id,
            defaults={'is_active': is_active}
        )
        logger.info(f"Updated local doctor record {doctor_id} to is_active={is_active}")

    ch.basic_ack(delivery_tag=method.delivery_tag)

def start_consumer():
    """
    Connects to RabbitMQ and starts consuming messages from the healthcare_events exchange.
    """
    while True:
        try:
            rabbitmq_host = os.getenv('RABBITMQ_HOST', 'localhost')
            connection = pika.BlockingConnection(pika.ConnectionParameters(host=rabbitmq_host))
            channel = connection.channel()

            channel.exchange_declare(exchange='healthcare_events', exchange_type='topic', durable=True)

            # Declare a unique, exclusive queue for this service instance
            result = channel.queue_declare(queue='', exclusive=True)
            queue_name = result.method.queue

            # Bind the queue to the exchange to listen for doctor status changes
            channel.queue_bind(exchange='healthcare_events', queue=queue_name, routing_key='doctor.status_changed')

            logger.info('Waiting for events. To exit press CTRL+C')
            channel.basic_consume(queue=queue_name, on_message_callback=callback)
            channel.start_consuming()
        except pika.exceptions.AMQPConnectionError as e:
            logger.error(f"RabbitMQ connection failed: {e}. Retrying in 5 seconds...")
            time.sleep(5)
        except Exception as e:
            logger.error(f"An unexpected error occurred in the consumer: {e}. Restarting...")
            time.sleep(5)
