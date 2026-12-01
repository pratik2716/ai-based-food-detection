"""
AI Based Food & Kolhapuri Vegetable Detection - Model Evaluation Script
Evaluates the trained YOLO model (models/best.pt) on the test dataset split.
"""

from pathlib import Path
from ultralytics import YOLO

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "models" / "best.pt"
DATA_PATH = BASE_DIR / "dataset" / "data.yaml"

def evaluate_model():
    print("=" * 65)
    print("AI Based Food & Kolhapuri Vegetable Detection - Model Evaluation")
    print("=" * 65)

    if not MODEL_PATH.exists():
        print(f"Error: Trained model weights not found at {MODEL_PATH}")
        return

    if not DATA_PATH.exists():
        print(f"Error: Dataset configuration not found at {DATA_PATH}")
        return

    print(f"Loading model: {MODEL_PATH}")
    model = YOLO(str(MODEL_PATH))

    print(f"Running validation on test split using {DATA_PATH}...")
    metrics = model.val(
        data=str(DATA_PATH),
        split="test",
        imgsz=384,
        device="cpu",
        plots=True
    )

    print("\n" + "=" * 65)
    print("TEST EVALUATION RESULTS SUMMARY")
    print("=" * 65)
    print(f"Overall mAP@50:       {metrics.box.map50 * 100:.2f}%")
    print(f"Overall mAP@50-95:    {metrics.box.map * 100:.2f}%")
    print(f"Precision (all):      {metrics.box.mp * 100:.2f}%")
    print(f"Recall (all):         {metrics.box.mr * 100:.2f}%")
    print("=" * 65)

if __name__ == "__main__":
    evaluate_model()
