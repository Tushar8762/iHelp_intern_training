# AI-Based Vegetable Quality Detection using YOLOv8

## Project Overview

This project uses the YOLOv8 object detection model to identify healthy and rotten vegetables from images.

The model was trained on a custom vegetable quality dataset and can detect multiple vegetables in a single image.

---

## Features

- Detects healthy and rotten vegetables
- Uses YOLOv8n
- Generates confidence scores
- Calculates Precision, Recall, F1 Score and mAP
- Saves prediction images automatically

---

## Technologies Used

- Python
- YOLOv8
- Ultralytics
- OpenCV
- Pandas

---

## Folder Structure

```
vegetable_quality_detection/
│
├── dataset/
├── models/
├── results/
├── test_images/
├── train.py
├── detect.py
├── evaluate.py
├── README.md
├── RESULTS.md
```

---

## Training

Run:

```bash
python3 train.py
```

---

## Detection

Run:

```bash
python3 detect.py
```

---

## Evaluation

Run:

```bash
python3 evaluate.py
```

---

## Output

The project predicts:

- Healthy Carrot
- Healthy Potato
- Rotten Carrot
- Rotten Potato

with confidence scores and bounding boxes.
