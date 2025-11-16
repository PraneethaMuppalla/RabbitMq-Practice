import pika
import time
import random

from pika.exchange_type import ExchangeType

connection_paramters = pika.ConnectionParameters('localhost')

connection = pika.BlockingConnection(connection_paramters)

channel = connection.channel()

# channel.queue_declare(queue='letterbox')
channel.exchange_declare(exchange='routing',exchange_type=ExchangeType.direct)


message = f"Sending messageId:"

# channel.basic_publish(exchange="routing",routing_key='payments only',body=message)
channel.basic_publish(exchange="routing",routing_key='both',body=message)
print(f"sent message: {message}")
