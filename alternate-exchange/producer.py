import pika
from pika.exchange_type import ExchangeType


connection_parameters = pika.ConnectionParameters('localhost')

connection = pika.BlockingConnection(connection_parameters)
channel = connection.channel()

# Declare exchanges correctly
channel.exchange_declare(exchange='altexchange', exchange_type=ExchangeType.fanout)

channel.exchange_declare(
    exchange='mainexchange',
    exchange_type=ExchangeType.direct,
    arguments={'alternate-exchange': "altexchange"}
)



message = "Hello this is my  message"

# channel.basic_publish(
#     exchange='',
#     routing_key='jobs',
#     body='task',
#     properties=pika.BasicProperties(
#         delivery_mode=2  # Make message persistent
#     )
# )

channel.basic_publish(exchange='mainexchange', routing_key='sample', body=message,properties=pika.BasicProperties(delivery_mode=2))

print(f'sent message: {message}')
connection.close()




