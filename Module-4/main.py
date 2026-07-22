from ultralytics import YOLO
from config import *

model = YOLO(MODEL_PATH)

image_path = input("Enter image path: ")

results = model.predict(
    source=image_path,
    conf=CONFIDENCE_THRESHOLD,
    save=True,
    show=True
)

print("\nPredictions:")

for box in results[0].boxes:
    cls = int(box.cls[0])
    conf = float(box.conf[0])

    print(f"Class: {model.names[cls]}")
    print(f"Confidence: {conf:.3f}")
    print("-" * 30)

print("Pipeline executed successfully!")