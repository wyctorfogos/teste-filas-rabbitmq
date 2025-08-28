import pika
import time

# Conecta ao RabbitMQ
connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
channel = connection.channel()

# Garante que a fila existe
channel.queue_declare(queue='fila_atendimentos')

# Callback para processar mensagens
def processar_mensagem(ch, method, properties, body):
    print("Mensagem recebida:", body.decode())
    # Aqui você processa a mensagem
    time.sleep(1)  # Simula processamento
    print("Mensagem processada")
    # Confirma que a mensagem foi processada (ack)
    ch.basic_ack(delivery_tag=method.delivery_tag)

# Configura para consumir mensagens
channel.basic_consume(queue='fila_atendimentos', on_message_callback=processar_mensagem)

print("Aguardando mensagens...")
channel.start_consuming()
