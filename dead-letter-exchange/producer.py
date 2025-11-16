import pika
from pika.exchange_type import ExchangeType


connection_parameters = pika.ConnectionParameters('localhost')

connection = pika.BlockingConnection(connection_parameters)
channel = connection.channel()

# Declare exchanges correctly
channel.exchange_declare(exchange='mainexchange', exchange_type=ExchangeType.direct)


message = "This message will expire"






channel.basic_publish(exchange='mainexchange', routing_key='test', body=message,properties=pika.BasicProperties(delivery_mode=2))

print(f'sent message: {message}')
connection.close()




