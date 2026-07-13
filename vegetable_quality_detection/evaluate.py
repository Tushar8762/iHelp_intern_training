import pandas as pd

# Path to YOLO training results
results_file = "/Users/tushar8762/iHelp_intern_training/runs/detect/results/vegetable_quality/results.csv"

# Read CSV
df = pd.read_csv(results_file)

# Last epoch results
last = df.iloc[-1]

precision = last["metrics/precision(B)"]
recall = last["metrics/recall(B)"]
map50 = last["metrics/mAP50(B)"]
map5095 = last["metrics/mAP50-95(B)"]

box_loss = last["train/box_loss"]
cls_loss = last["train/cls_loss"]
dfl_loss = last["train/dfl_loss"]

# Calculate F1 Score
f1 = 2 * precision * recall / (precision + recall)

print("=" * 50)
print(" Vegetable Quality Detection Evaluation")
print("=" * 50)

print(f"Precision      : {precision:.3f}")
print(f"Recall         : {recall:.3f}")
print(f"F1 Score       : {f1:.3f}")
print(f"mAP@50         : {map50:.3f}")
print(f"mAP@50-95      : {map5095:.3f}")

print("\nTraining Losses")
print("-" * 50)
print(f"Box Loss       : {box_loss:.4f}")
print(f"Class Loss     : {cls_loss:.4f}")
print(f"DFL Loss       : {dfl_loss:.4f}")

print("=" * 50)
print("Evaluation completed successfully!")