import pika
from pika.exchange_type import ExchangeType


connection_parameters = pika.ConnectionParameters('localhost')

connection = pika.BlockingConnection(connection_parameters)
channel = connection.channel()

# Declare exchanges correctly
channel.exchange_declare(exchange='acc-reject-exchange', exchange_type=ExchangeType.fanout)


message = "Lets see if this message is accepted or rejected"





while(True):
    channel.basic_publish(exchange='acc-reject-exchange', routing_key='', body=message,properties=pika.BasicProperties(delivery_mode=2))
    print(f'sent message: {message}')
    
    input("Press Enter to send another message")

connection.close()
