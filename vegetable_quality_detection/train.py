from ultralytics import YOLO

# Load the pretrained YOLOv8 Nano model
model = YOLO("yolov8n.pt")

# Train the model
results = model.train(
    data="dataset/data.yaml",
    epochs=50,
    imgsz=640,
    batch=8,
    project="results",
    name="vegetable_quality"
)

print("Training completed successfully!")