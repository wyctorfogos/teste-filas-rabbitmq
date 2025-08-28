import pika

# URL de conexão para RabbitMQ local
url = 'amqp://guest:guest@localhost:5672/'
params = pika.URLParameters(url)

connection = pika.BlockingConnection(params)
channel = connection.channel()

# Garante que a fila existe
channel.queue_declare(queue='fila_atendimentos')

# Envia 5 mensagens
for i in range(5):
    mensagem = f"Atendimento {i}"
    channel.basic_publish(exchange='',
                          routing_key='fila_atendimentos',
                          body=mensagem)
    print("Mensagem enviada:", mensagem)

connection.close()
