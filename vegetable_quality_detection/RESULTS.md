# Vegetable Quality Detection - Results

## Project Summary

This project uses YOLOv8 for detecting the quality of vegetables by classifying them into healthy and rotten categories.

---

## Model Information

- Model: YOLOv8n
- Epochs: 50
- Framework: Ultralytics YOLOv8
- Training Device: Apple MacBook Air (CPU)

---

## Evaluation Metrics

- Precision: 0.790
- Recall: 0.826
- F1 Score: 0.808
- mAP@50: 0.855
- mAP@50-95: 0.707

---

## Training Loss

- Box Loss: 0.3164
- Classification Loss: 0.4486
- DFL Loss: 0.9576

---

## Classes

- Healthy Carrot
- Healthy Potato
- Rotten Carrot
- Rotten Potato

---

## Output

The trained model successfully detects vegetables and predicts whether they are healthy or rotten with confidence scores.

---

## Files Generated

- best.pt
- last.pt
- results.csv
- results.png
- confusion_matrix.png
- PR_curve.png
- BoxF1_curve.png
