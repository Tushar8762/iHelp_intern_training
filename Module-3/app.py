from fastapi import FastAPI, UploadFile, File
from ultralytics import YOLO
from PIL import Image

app = FastAPI(title="Vegetable Quality Detection API")

# Load the trained model
model = YOLO("../runs/detect/results/vegetable_quality/weights/best.pt")

@app.get("/")
def home():
    return {"message": "Vegetable Quality Detection API is running"}

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    image = Image.open(file.file)

    results = model.predict(
        source=image,
        conf=0.60
    )

    predictions = []

    for box in results[0].boxes:
        cls = int(box.cls[0])
        conf = float(box.conf[0])

        predictions.append({
            "class": model.names[cls],
            "confidence": round(conf, 3)
        })

    return {"predictions": predictions}