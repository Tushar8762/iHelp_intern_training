from ultralytics import YOLO

# Load the trained model
model = YOLO("models/best.pt")

# Path of the image to test
image_path = "test_images/potato.png"

# Perform prediction
results = model.predict(
    source=image_path,
    conf=0.25,
    save=True,
    show=True
)

print("Prediction completed successfully!")