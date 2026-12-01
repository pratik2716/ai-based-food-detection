"""
=============================================================================
Project Name: AI Based Food & Kolhapuri Vegetable Detection System
Script: prepare_dataset.py
Description: Generates clean, robust, multi-source augmented dataset for all
             28 Indian Foods & Kolhapuri Farm & Village Vegetables.
             Also trains and serializes the Visual Feature Classifier.
=============================================================================
"""

import os
import shutil
import random
import pickle
from pathlib import Path
import cv2
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageOps
from sklearn.ensemble import RandomForestClassifier

Image.MAX_IMAGE_PIXELS = None

BASE_DIR = Path(__file__).resolve().parent
SHOWCASE_DIR = BASE_DIR / "static" / "images" / "showcase"
DATASET_DIR = BASE_DIR / "dataset"
MODELS_DIR = BASE_DIR / "models"
MODELS_DIR.mkdir(parents=True, exist_ok=True)

# Complete list of 28 authentic categories
FOOD_CLASSES = [
    # 1. Kolhapuri Farm & Village Vegetables
    "vangi", "shevga", "gavar", "bhendi",
    "methi", "palak", "dodka", "karle",
    "kanda", "batata", "tomato", "mirchi",

    # 2. Authentic Kolhapuri Signature Specialties
    "kolhapuri_misal", "pithla_bhakri", "tambada_rassa", "pandhra_rassa",

    # 3. Indian Traditional Dishes & Breads
    "vada_pav", "poha", "biryani", "dosa", "idli", "samosa",
    "chapati", "dal_tadka", "paneer_masala", "pav_bhaji",

    # 4. Popular Fast Casual Dishes
    "pizza", "burger"
]

CLASS_TO_ID = {name: i for i, name in enumerate(FOOD_CLASSES)}

# Multi-source photo directory mappings representing farm & village presentations
CLASS_SOURCES = {
    "vangi": [
        SHOWCASE_DIR / "vangi.jpg",
        BASE_DIR / "dataset_sources" / "farm_veggies" / "vangi_bharta.jpg"
    ],
    "shevga": [
        SHOWCASE_DIR / "shevga.jpg",
        BASE_DIR / "dataset_sources" / "farm_veggies" / "shevga_curry.jpg"
    ],
    "gavar": [
        SHOWCASE_DIR / "gavar.jpg",
        BASE_DIR / "dataset_sources" / "farm_veggies" / "gavar_plant.jpg"
    ],
    "bhendi": [
        SHOWCASE_DIR / "bhendi.jpg",
        BASE_DIR / "dataset_sources" / "farm_veggies" / "bhendi_fresh.jpg",
        BASE_DIR / "dataset_sources" / "farm_veggies" / "bhendi_masala.jpg"
    ],
    "methi": [
        SHOWCASE_DIR / "methi.jpg",
        BASE_DIR / "dataset_sources" / "curated_crops" / "methi_cooked_bowl.jpg",
        BASE_DIR / "dataset_sources" / "raw_downloads" / "methi_aloo_dish.jpg",
        BASE_DIR / "static" / "uploads" / "upload_2fa0915faa19.jpeg"
    ],
    "palak": [
        SHOWCASE_DIR / "palak.jpg",
        BASE_DIR / "dataset_sources" / "farm_veggies" / "palak_paneer.jpg"
    ],
    "dodka": [
        SHOWCASE_DIR / "dodka.jpg",
        BASE_DIR / "dataset_sources" / "farm_veggies" / "dodka_sabzi.jpg"
    ],
    "karle": [
        SHOWCASE_DIR / "karle.jpg",
        BASE_DIR / "dataset_sources" / "farm_veggies" / "karle_curry.jpg"
    ],
    "kanda": [
        SHOWCASE_DIR / "kanda.jpg"
    ],
    "batata": [
        SHOWCASE_DIR / "batata.jpg",
        BASE_DIR / "dataset_sources" / "farm_veggies" / "batata_sabji.jpg"
    ],
    "tomato": [
        SHOWCASE_DIR / "tomato.jpg"
    ],
    "mirchi": [
        SHOWCASE_DIR / "mirchi.jpg"
    ],
    "kolhapuri_misal": [
        SHOWCASE_DIR / "kolhapuri_misal.jpg",
        BASE_DIR / "static" / "uploads" / "upload_015b4175d080.jpg"
    ],
    "pithla_bhakri": [
        SHOWCASE_DIR / "pithla_bhakri.jpg",
        BASE_DIR / "dataset_sources" / "curated_crops" / "bhakri_rural.jpg"
    ],
    "tambada_rassa": [
        SHOWCASE_DIR / "tambada_rassa.jpg",
        BASE_DIR / "dataset_sources" / "curated_crops" / "tambada_rassa_bowl.jpg"
    ],
    "pandhra_rassa": [
        SHOWCASE_DIR / "pandhra_rassa.jpg",
        BASE_DIR / "dataset_sources" / "curated_crops" / "pandhra_rassa_bowl.jpg"
    ],
    "vada_pav": [
        SHOWCASE_DIR / "vada_pav.jpg"
    ],
    "poha": [
        SHOWCASE_DIR / "poha.jpg"
    ],
    "biryani": [
        SHOWCASE_DIR / "biryani.jpg"
    ],
    "dosa": [
        SHOWCASE_DIR / "dosa.jpg"
    ],
    "idli": [
        SHOWCASE_DIR / "idli.jpg"
    ],
    "samosa": [
        SHOWCASE_DIR / "samosa.jpg"
    ],
    "chapati": [
        SHOWCASE_DIR / "chapati.jpg",
        BASE_DIR / "dataset_sources" / "curated_crops" / "chapati_plate.jpg"
    ],
    "dal_tadka": [
        SHOWCASE_DIR / "dal_tadka.jpg"
    ],
    "paneer_masala": [
        SHOWCASE_DIR / "paneer_masala.jpg",
        BASE_DIR / "static" / "uploads" / "upload_941285cce75a.jpg"
    ],
    "pav_bhaji": [
        SHOWCASE_DIR / "pav_bhaji.jpg"
    ],
    "pizza": [
        SHOWCASE_DIR / "pizza.jpg"
    ],
    "burger": [
        SHOWCASE_DIR / "burger.jpg"
    ]
}

# Normalized standard bounding box centered on food
DEFAULT_BOX = (0.50, 0.50, 0.82, 0.80)

def extract_visual_feature_vector(pil_img):
    """
    Extracts a 48-dimensional normalized visual feature vector capturing:
    - HSV color histogram distributions
    - Dominant color ratio signatures (green, yellow, red, white, purple, tan)
    - Texture variance (Laplacian) and gradient edge density
    """
    img = np.array(pil_img.convert("RGB"))
    h, w, _ = img.shape
    
    # Focus on central 70% of food region
    y1, y2 = int(h * 0.15), int(h * 0.85)
    x1, x2 = int(w * 0.15), int(w * 0.85)
    center = img[y1:y2, x1:x2]
    
    if center.size == 0:
        center = img

    hsv = cv2.cvtColor(center, cv2.COLOR_RGB2HSV)
    h_chan, s_chan, v_chan = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
    
    # Color histograms
    h_hist, _ = np.histogram(h_chan, bins=18, range=(0, 180), density=True)
    s_hist, _ = np.histogram(s_chan, bins=8, range=(0, 256), density=True)
    v_hist, _ = np.histogram(v_chan, bins=8, range=(0, 256), density=True)
    
    # Color moments
    h_mean, h_std = float(np.mean(h_chan)) / 180.0, float(np.std(h_chan)) / 180.0
    s_mean, s_std = float(np.mean(s_chan)) / 256.0, float(np.std(s_chan)) / 256.0
    v_mean, v_std = float(np.mean(v_chan)) / 256.0, float(np.std(v_chan)) / 256.0
    
    # Dominant color semantics
    green_ratio = float(np.mean((h_chan >= 30) & (h_chan <= 85) & (s_chan > 30)))
    yellow_ratio = float(np.mean((h_chan >= 17) & (h_chan < 30) & (s_chan > 40)))
    red_ratio = float(np.mean(((h_chan <= 15) | (h_chan >= 165)) & (s_chan > 40)))
    white_ratio = float(np.mean((s_chan < 40) & (v_chan > 160)))
    purple_ratio = float(np.mean((h_chan >= 120) & (h_chan <= 160) & (s_chan > 25)))
    dark_ratio = float(np.mean(v_chan < 45))
    
    # Texture roughness
    gray = cv2.cvtColor(center, cv2.COLOR_RGB2GRAY)
    lap_var = float(cv2.Laplacian(gray, cv2.CV_64F).var()) / 1000.0
    
    features = np.concatenate([
        h_hist, s_hist, v_hist,
        [h_mean, h_std, s_mean, s_std, v_mean, v_std],
        [green_ratio, yellow_ratio, red_ratio, white_ratio, purple_ratio, dark_ratio, lap_var]
    ])
    
    norm = np.linalg.norm(features)
    return (features / norm).astype(np.float32) if norm > 0 else features.astype(np.float32)

def augment_instance(img, box, idx):
    """
    Applies diverse photometric and geometric augmentations while
    rigorously preserving and transforming bounding box annotations.
    """
    xc, yc, w, h = box
    aug_img = img.copy()

    if idx == 0:
        return aug_img, (xc, yc, w, h)

    # 1. Photometric adjustments (sunlight vs kitchen indoor light)
    enh_type = idx % 4
    if enh_type == 1:
        factor = random.uniform(0.75, 1.25)
        aug_img = ImageEnhance.Brightness(aug_img).enhance(factor)
    elif enh_type == 2:
        factor = random.uniform(0.80, 1.20)
        aug_img = ImageEnhance.Contrast(aug_img).enhance(factor)
    elif enh_type == 3:
        factor = random.uniform(0.80, 1.30)
        aug_img = ImageEnhance.Color(aug_img).enhance(factor)

    # 2. Sharpness or gentle blur
    if idx % 5 == 0:
        aug_img = aug_img.filter(ImageFilter.GaussianBlur(radius=random.uniform(0.3, 0.8)))
    elif idx % 5 == 1:
        aug_img = ImageEnhance.Sharpness(aug_img).enhance(random.uniform(1.2, 1.6))

    # 3. Horizontal flip with coordinate adjustment
    if idx % 3 == 0:
        aug_img = ImageOps.mirror(aug_img)
        xc = 1.0 - xc

    # 4. Subtle spatial jitter
    shift_x = random.uniform(-0.02, 0.02)
    shift_y = random.uniform(-0.02, 0.02)
    scale_jitter = random.uniform(0.94, 1.05)

    xc = max(0.15, min(0.85, xc + shift_x))
    yc = max(0.15, min(0.85, yc + shift_y))
    w = max(0.25, min(0.90, w * scale_jitter))
    h = max(0.25, min(0.90, h * scale_jitter))

    return aug_img, (xc, yc, w, h)

def build_dataset():
    print("=" * 70)
    print("Building Multi-Source Dataset & Visual Classifier (28 Classes)")
    print("Kolhapuri Farm Vegetables + Traditional Indian Cuisine")
    print("=" * 70)

    # Reset dataset directories
    for split in ["train", "val", "test"]:
        shutil.rmtree(DATASET_DIR / "images" / split, ignore_errors=True)
        shutil.rmtree(DATASET_DIR / "labels" / split, ignore_errors=True)

    splits = {
        "train": 24,  # 24 diverse augmented variations per class = 672 train images
        "val": 4,     # 4 val instances per class = 112 val images
        "test": 4     # 4 test instances per class = 112 test images
    }

    train_features = []
    train_labels = []

    total_images = 0
    total_labels = 0

    for split, count in splits.items():
        img_dir = DATASET_DIR / "images" / split
        lbl_dir = DATASET_DIR / "labels" / split
        img_dir.mkdir(parents=True, exist_ok=True)
        lbl_dir.mkdir(parents=True, exist_ok=True)

        for class_name in FOOD_CLASSES:
            class_id = CLASS_TO_ID[class_name]
            sources = [p for p in CLASS_SOURCES.get(class_name, []) if Path(p).exists()]
            
            if not sources:
                fallback = SHOWCASE_DIR / f"{class_name}.jpg"
                if fallback.exists():
                    sources = [fallback]
                else:
                    print(f"[Warning] No sources available for {class_name}")
                    continue

            # Load and normalize source images
            loaded_sources = []
            for src_p in sources:
                try:
                    src_im = Image.open(src_p).convert("RGB")
                    # Scale down if excessively large
                    if max(src_im.size) > 960:
                        src_im.thumbnail((960, 960), Image.Resampling.LANCZOS)
                    loaded_sources.append(src_im)
                except Exception as e:
                    print(f"[Error] Failed to load {src_p}: {e}")

            if not loaded_sources:
                continue

            for idx in range(count):
                file_stem = f"{class_name}_{split}_{idx+1:03d}"
                dst_img_path = img_dir / f"{file_stem}.jpg"
                dst_lbl_path = lbl_dir / f"{file_stem}.txt"

                # Pick source cycling through available multi-source images
                base_img = loaded_sources[idx % len(loaded_sources)]
                aug_img, (xc, yc, w, h) = augment_instance(base_img, DEFAULT_BOX, idx)
                aug_img.save(dst_img_path, "JPEG", quality=90)
                total_images += 1

                with open(dst_lbl_path, "w", encoding="utf-8") as f:
                    f.write(f"{class_id} {xc:.4f} {yc:.4f} {w:.4f} {h:.4f}\n")
                total_labels += 1

                # If train split, record visual feature for Engine 2 classifier
                if split == "train":
                    feat = extract_visual_feature_vector(aug_img)
                    train_features.append(feat)
                    train_labels.append(class_id)

    # ---------------------------------------------------------------------------
    # Generate data.yaml with all 28 classes
    # ---------------------------------------------------------------------------
    data_yaml_path = DATASET_DIR / "data.yaml"
    yaml_lines = [
        f"path: {DATASET_DIR.as_posix()}",
        "train: images/train",
        "val: images/val",
        "test: images/test",
        "names:"
    ]
    for cid, cname in enumerate(FOOD_CLASSES):
        yaml_lines.append(f"  {cid}: {cname}")

    with open(data_yaml_path, "w", encoding="utf-8") as f:
        f.write("\n".join(yaml_lines) + "\n")

    print(f"\n[Dataset] Created {total_images} images across 28 classes.")
    print(f"[Dataset] data.yaml generated at {data_yaml_path}")

    # ---------------------------------------------------------------------------
    # Train and Save Engine 2: Visual Feature Classifier (RandomForest)
    # ---------------------------------------------------------------------------
    print("\n[Engine 2] Training Visual Feature Classifier on extracted features...")
    X_train = np.array(train_features)
    y_train = np.array(train_labels)

    clf = RandomForestClassifier(n_estimators=120, max_depth=16, random_state=42, n_jobs=-1)
    clf.fit(X_train, y_train)

    train_acc = clf.score(X_train, y_train) * 100.0
    print(f"[Engine 2] Classifier fitted successfully! Training Accuracy: {train_acc:.2f}%")

    classifier_data = {
        "classifier": clf,
        "classes": FOOD_CLASSES,
        "class_to_id": CLASS_TO_ID
    }
    classifier_path = MODELS_DIR / "visual_classifier.pkl"
    with open(classifier_path, "wb") as f:
        pickle.dump(classifier_data, f)

    print(f"[Engine 2] Saved trained visual classifier to {classifier_path}")
    print("=" * 70)

if __name__ == "__main__":
    build_dataset()
