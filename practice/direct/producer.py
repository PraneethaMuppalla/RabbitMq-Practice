import pika

from pika.exchange_type import ExchangeType

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))

channel = connection.channel()

channel.exchange_declare(exchange='direct_exchange', exchange_type=ExchangeType.direct)

message = 'This is a message from the producer'



channel.basic_publish(exchange='direct_exchange', routing_key='analytics', body=message)

print(f'sent message: {message}')

connection.close()