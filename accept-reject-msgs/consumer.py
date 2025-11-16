import pika
from pika.exchange_type import ExchangeType


connection_parameters = pika.ConnectionParameters('localhost')

def on_message_received(ch, method,properties,body):
    print(f'received new message in dlx: {body}')
    print(f'delivery tag: {method.delivery_tag}')
    if(method.delivery_tag % 5 == 0):
        ch.basic_nack(method.delivery_tag,multiple=True, requeue=True)




# connection_parameters = pika.ConnectionParameters('localhost')

connection = pika.BlockingConnection(connection_parameters)

channel = connection.channel()

channel.exchange_declare(exchange='acc-reject-exchange',exchange_type=ExchangeType.fanout)



channel.queue_declare(
    queue='accept-reject-queue', 
)
channel.queue_bind('accept-reject-queue', 'acc-reject-exchange', '')



channel.basic_consume(queue='accept-reject-queue', on_message_callback=on_message_received)




print('starting consuming')

channel.start_consuming()




