
import pika
import time
import random

def on_message_received(ch,method,properties,body):
    processing_time = random.randint(3,6)
    print(f"received new messgae:{body}, will take {processing_time} to process")
    time.sleep(processing_time)
    time.sleep(5)
    ch.basic_nack(delivery_tag=method.delivery_tag, requeue=True)
    print("Finished Processing the message")


connection_paramters = pika.ConnectionParameters('localhost')

connection = pika.BlockingConnection(connection_paramters)

channel = connection.channel()




channel.queue_declare(queue='letterbox')

channel.basic_qos(prefetch_count=1)

channel.basic_consume(queue='letterbox',on_message_callback=on_message_received)



print("Starting consuming")

channel.start_consuming()
