import pika
import time
import random

from pika.exchange_type import ExchangeType

connection_paramters = pika.ConnectionParameters('localhost')

connection = pika.BlockingConnection(connection_paramters)

channel = connection.channel()

# channel.queue_declare(queue='letterbox')
channel.exchange_declare(exchange='pubsub',exchange_type=ExchangeType.fanout)


message = f"Sending messageId:"

channel.basic_publish(exchange="pubsub",routing_key='',body=message)

print(f"sent message: {message}")
time.sleep(random.randint(0,1))

