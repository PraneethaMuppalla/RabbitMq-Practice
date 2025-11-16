import pika
from pika.exchange_type import ExchangeType


connection_parameters = pika.ConnectionParameters('localhost')

def on_message_received(ch, method,properties,body):
    print(f'received new message: {body}')

def alt_queue_on_message_received(ch, method,properties,body):
    print(f'received new message in alternate queue: {body}')

# connection_parameters = pika.ConnectionParameters('localhost')

connection = pika.BlockingConnection(connection_parameters)

channel = connection.channel()

channel.exchange_declare(exchange='altexchange',exchange_type=ExchangeType.fanout)

channel.exchange_declare(exchange='mainexchange',
                         exchange_type=ExchangeType.direct,
                         arguments={'alternate-exchange':"altexchange"}
                         )

channel.queue_declare(queue='altexchangequeue',durable=True)
channel.queue_bind('altexchangequeue','altexchange')
channel.basic_consume(queue='altexchangequeue',auto_ack=True,on_message_callback=alt_queue_on_message_received)


channel.queue_declare(queue='mainexchangequeue',durable=True)
channel.queue_bind('mainexchangequeue','mainexchange','test' )

channel.basic_consume(queue='mainexchangequeue',auto_ack=True,on_message_callback=on_message_received)

print('starting consuming')

channel.start_consuming()




