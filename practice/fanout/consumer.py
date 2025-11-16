import pika
from pika.exchange_type import ExchangeType

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))

def on_message_received(ch, method, properties, body):
    print(f'received new message: {body}')
    ch.basic_ack(delivery_tag=method.delivery_tag)

channel = connection.channel()



channel.exchange_declare(exchange='fanout_exchange', exchange_type=ExchangeType.fanout)

# temporary queue is created and bound to the exchange

queue = channel.queue_declare(queue='',exclusive=True)

channel.queue_bind(exchange='fanout_exchange', queue=queue.method.queue)

channel.basic_consume(queue=queue.method.queue, on_message_callback=on_message_received)

print('starting consuming')

channel.start_consuming()