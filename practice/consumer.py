import pika
import time
import random
def on_message_received(ch, method, properties, body):
    print(f"Received new message: {body}")
    random_sleep = random.randint(1,6)
    
    print(f"sleeping for {random_sleep} seconds")
    time.sleep(random_sleep)
    ch.basic_ack(delivery_tag=method.delivery_tag)
    # time.sleep(5)
    # ch.basic_ack(delivery_tag=method.delivery_tag)
    # ch.basic_nack(delivery_tag=method.delivery_tag, requeue=False)

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))

channel = connection.channel()

# channel.queue_declare(queue='practice',arguments={
#         'x-message-ttl': 30000  # 10 seconds
#     })

channel.queue_declare(queue='practice')

channel.basic_qos(prefetch_count=1)
message = 'Hello, World!'

channel.basic_consume(queue='practice', on_message_callback=on_message_received)

print("Starting consuming")

channel.start_consuming()

# connection.close()