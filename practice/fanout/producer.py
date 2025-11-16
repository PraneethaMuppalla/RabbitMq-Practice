import pika

from pika.exchange_type import ExchangeType

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))

channel = connection.channel()

channel.exchange_declare(exchange='fanout_exchange', exchange_type=ExchangeType.fanout)

message = 'This is a message from the producer'

channel.basic_publish(exchange='fanout_exchange', routing_key='fanout', body=message)

print(f'sent message: {message}')



