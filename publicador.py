import paho.mqtt.client as mqtt
import time
from dados_simulados import gerar_dados
import json

broker = "10.110.18.11"
port = 1883
topic = "atividade/sensores"

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)

client.connect(broker, port, 60)
client.loop_start()

while True:
    mensagem = json.dumps(gerar_dados())
    
    client.publish(topic, mensagem)
    print(f"Enviado: {mensagem}")
    time.sleep(15)