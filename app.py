from flask import Flask, jsonify, render_template
import paho.mqtt.client as mqtt
from flask_cors import CORS
import requests
import json

app = Flask(__name__)
CORS(app)

API_KEY = "3LHR2N55G8MC5E8O"
channel_id = ""

ultimo_valor = {}

broker = "10.110.18.11"
port = 1883
topic = "atividade/sensores"

def on_message(client, userdata, msg):
    global ultimo_valor
    mensagem = msg.payload.decode()
    ultimo_valor = json.loads(mensagem)
    enviar_dados()  

client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2)
client.on_message = on_message
client.connect(broker, port, 60)
client.subscribe(topic)
client.loop_start()  

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/dadosSensores")
def dadosSensores():
    return jsonify(ultimo_valor)

def enviar_dados():
    temperatura = ultimo_valor.get("temperatura")
    umidade = ultimo_valor.get("umidade")
    pressao = ultimo_valor.get("pressao")

    url = f"https://api.thingspeak.com/update?api_key={API_KEY}&field1={temperatura}&field2={umidade}&field3={pressao}"
    resposta = requests.get(url)

    print("Temperatura: ", temperatura, "°C")
    print("Umidade: ", umidade, "%")
    print("Pressão: ", pressao, "hPa")
    print("Resposta da API: ", resposta.text)

if __name__ == "__main__":
    app.run(debug=True)