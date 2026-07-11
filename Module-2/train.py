from ultralytics import YOLO
model = YOLO("yolov8n.pt")
model.train(
    data="dataset/data.yaml",
    epochs=2,
    imgsz=640,
    batch=8,
    project="results",
    name="helmet_detection"
)
print("Training completed successfully!")