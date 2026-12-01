"""
AI Based Food Detection - YOLO Model Training Script
Trains custom YOLO object detection model on the 26-class Indian Food
and Kolhapuri Farm & Village Vegetables dataset.
"""

import os
import shutil
from pathlib import Path
import torch
from ultralytics import YOLO

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "dataset" / "data.yaml"
OUTPUT_DIR = BASE_DIR / "runs" / "detect"
MODELS_DIR = BASE_DIR / "models"
BEST_MODEL_TARGET = MODELS_DIR / "best.pt"

MODELS_DIR.mkdir(parents=True, exist_ok=True)

if not DATA_PATH.exists():
    raise FileNotFoundError(f"Dataset configuration not found at {DATA_PATH}")

device = 0 if torch.cuda.is_available() else "cpu"
print(f"Training device selected: {device}")

def train_food_model(epochs=5, imgsz=320, batch=16):
    print("=" * 60)
    print("Training YOLO on Indian Foods & Kolhapuri Farm Vegetables...")
    print(f"Dataset: {DATA_PATH}")
    print(f"Epochs: {epochs}, Batch size: {batch}, Image size: {imgsz}")
    print("=" * 60)

    model = YOLO("yolo11n.pt")

    results = model.train(
        data=str(DATA_PATH),
        epochs=epochs,
        imgsz=imgsz,
        batch=batch,
        patience=5,
        device=device,
        workers=0,
        mosaic=0.0,
        mixup=0.0,
        project=str(OUTPUT_DIR),
        name="kolhapuri_food_detector",
        exist_ok=True,
        plots=True,
        verbose=True
    )

    # Copy best weights to models/best.pt
    trained_best = Path(results.save_dir) / "weights" / "best.pt"
    if trained_best.exists():
        print(f"\nTraining completed! Copying {trained_best} to {BEST_MODEL_TARGET}...")
        shutil.copy2(trained_best, BEST_MODEL_TARGET)
        print(f"Model successfully saved to {BEST_MODEL_TARGET}")
    else:
        last_weights = Path(results.save_dir) / "weights" / "last.pt"
        if last_weights.exists():
            print(f"Best weights not found, using last.pt -> {BEST_MODEL_TARGET}")
            shutil.copy2(last_weights, BEST_MODEL_TARGET)

    # Quick validation report
    print("\nEvaluating model on validation split...")
    val_model = YOLO(str(BEST_MODEL_TARGET))
    val_metrics = val_model.val(data=str(DATA_PATH), imgsz=imgsz, device=device)
    print("\n--- MODEL VALIDATION METRICS ---")
    print(f"mAP@50:    {val_metrics.box.map50:.4f}")
    print(f"mAP@50-95: {val_metrics.box.map:.4f}")

if __name__ == "__main__":
    train_food_model()
