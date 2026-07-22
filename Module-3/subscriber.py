import paho.mqtt.client as mqtt

BROKER = "broker.hivemq.com"
TOPIC = "vegetable/detection"

def on_connect(client, userdata, flags, rc):
    print("Connected!")
    client.subscribe(TOPIC)

def on_message(client, userdata, msg):
    print("Received:", msg.payload.decode())

client = mqtt.Client()

client.on_connect = on_connect
client.on_message = on_message

client.connect(BROKER, 1883)

client.loop_forever()