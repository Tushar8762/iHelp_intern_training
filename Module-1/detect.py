from ultralytics import YOLO
import os

# Load the pretrained YOLOv8 model
model = YOLO("yolov8n.pt")

# Path to input image
image_path = "images/test.jpg"

# Run object detection
results = model(image_path)

# Create output folder if it doesn't exist
os.makedirs("outputs", exist_ok=True)

# Save the detected image
results[0].save(filename="outputs/result.jpg")

print("Object detection completed successfully!")
print("Check the outputs folder for result.jpg") 