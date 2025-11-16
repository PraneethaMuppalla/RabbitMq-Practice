import pika

from pika.exchange_type import ExchangeType

connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))

channel = connection.channel()

channel.exchange_declare(exchange='topic_exchange', exchange_type=ExchangeType.topic)

message = 'This is a message from the producer'

channel.basic_publish(exchange='topic_exchange', routing_key='user.europe.payments', body=message)

print(f'sent message: {message}')

business_order_message = 'A european business ordered goods'

channel.basic_publish(exchange='topic_exchange', routing_key='business.europe.order', body=business_order_message)

print(f'sent message: {business_order_message}')

connection.close()