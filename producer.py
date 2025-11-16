import pika
import time
import random

connection_paramters = pika.ConnectionParameters('localhost')

connection = pika.BlockingConnection(connection_paramters)

channel = connection.channel()

channel.queue_declare(queue='letterbox')


messageId = 1

while(True):
    message = f"Sending messageId: {messageId}"

    channel.basic_publish(exchange="",routing_key='letterbox',body=message)

    print(f"sent message: {message}")
    time.sleep(random.randint(0,1))
    messageId += 1
