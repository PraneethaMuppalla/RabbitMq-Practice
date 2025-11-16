import pika
from pika.exchange_type import ExchangeType


connection_parameters = pika.ConnectionParameters('localhost')

def dlx_on_message_received(ch, method,properties,body):
    print(f'received new message in dlx: {body}')


def on_message_received(ch, method,properties,body):
    print(f'received new message in mainexchange: {body}')
    ch.basic_nack(method.delivery_tag, requeue=True)

# connection_parameters = pika.ConnectionParameters('localhost')

connection = pika.BlockingConnection(connection_parameters)

channel = connection.channel()

channel.exchange_declare(exchange='mainexchange',exchange_type=ExchangeType.direct)


channel.exchange_declare(exchange='dlx',
                         exchange_type=ExchangeType.fanout
                         )

channel.queue_declare(
    queue='mainexchangequeue', 
    arguments={'x-dead-letter-exchange': 'dlx',  'x-message-ttl' : 5000})
channel.queue_bind('mainexchangequeue', 'mainexchange', 'test')



channel.queue_declare(
    queue='dlxqueue', 
    )
channel.queue_bind('dlxqueue', 'dlx')

channel.basic_consume(queue='dlxqueue',auto_ack=True, on_message_callback=dlx_on_message_received)

channel.basic_consume(queue='mainexchangequeue', on_message_callback=on_message_received)




print('starting consuming')

channel.start_consuming()




