import json
import paho.mqtt.client as mqtt

BROKER = "broker.hivemq.com"
TOPIC = "vegetable/detection"

prediction = {
    "class": "rotten potato",
    "confidence": 0.96
}

client = mqtt.Client()

client.connect(BROKER, 1883)

client.publish(TOPIC, json.dumps(prediction))

print("Prediction Published!")