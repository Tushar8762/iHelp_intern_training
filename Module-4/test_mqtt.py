import paho.mqtt.client as mqtt

client = mqtt.Client()

print("Connecting...")

client.connect("broker.hivemq.com", 1883, 60)

print("Connected successfully!")