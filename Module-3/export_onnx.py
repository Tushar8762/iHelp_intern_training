from ultralytics import YOLO

# Load your trained model
model = YOLO("../runs/detect/results/vegetable_quality/weights/best.pt")

# Export to ONNX
model.export(format="onnx")

print("Model exported successfully!")