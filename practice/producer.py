import pika
import time
import random
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))

channel = connection.channel()

# channel.queue_declare(queue='practice',arguments={
#         'x-message-ttl': 30000  # 10 seconds
#     })
channel.queue_declare(queue='practice')

channel.basic_qos(prefetch_count=1)

messageId = 1
while(messageId < 20):
    message = f'This is message {messageId}'
    messageId += 1
    channel.basic_publish(exchange='', routing_key='practice', body=message)
    random_sleep = random.randint(0,2)
    time.sleep(random_sleep)
    print(f"sleeping for {random_sleep} seconds")
    print(f" [x] Sent {message}")
    # time.sleep(random.randint(0,1))

connection.close()