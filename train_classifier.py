"""
Train Deep Learning YOLO Classifier for Indian Foods & Kolhapuri Farm & Village Produce
"""

import os
import shutil
import random
from pathlib import Path
from PIL import Image, ImageEnhance, ImageOps, ImageFilter
from ultralytics import YOLO

Image.MAX_IMAGE_PIXELS = None

BASE_DIR = Path(__file__).resolve().parent
CLS_DIR = BASE_DIR / "dataset_cls"
MODELS_DIR = BASE_DIR / "models"
MODELS_DIR.mkdir(parents=True, exist_ok=True)

FOOD_CLASSES = [
    "vangi", "shevga", "gavar", "bhendi",
    "methi", "palak", "dodka", "karle",
    "kanda", "batata", "tomato", "mirchi",
    "kolhapuri_misal", "pithla_bhakri", "tambada_rassa", "pandhra_rassa",
    "vada_pav", "poha", "biryani", "dosa", "idli", "samosa",
    "chapati", "dal_tadka", "paneer_masala", "pav_bhaji",
    "pizza", "burger"
]

SOURCES = {
    "methi": [
        "static/images/showcase/methi.jpg",
        "dataset_sources/curated_crops/methi_cooked_bowl.jpg",
        "dataset_sources/raw_downloads/methi_aloo_dish.jpg",
        "static/uploads/upload_2fa0915faa19.jpeg"
    ],
    "kolhapuri_misal": [
        "static/images/showcase/kolhapuri_misal.jpg",
        "static/uploads/upload_015b4175d080.jpg"
    ],
    "paneer_masala": [
        "static/images/showcase/paneer_masala.jpg",
        "static/uploads/upload_941285cce75a.jpg"
    ],
    "batata": [
        "static/images/showcase/batata.jpg",
        "dataset_sources/farm_veggies/batata_sabji.jpg"
    ],
    "bhendi": [
        "static/images/showcase/bhendi.jpg",
        "dataset_sources/farm_veggies/bhendi_fresh.jpg",
        "dataset_sources/farm_veggies/bhendi_masala.jpg"
    ],
    "vangi": [
        "static/images/showcase/vangi.jpg",
        "dataset_sources/farm_veggies/vangi_bharta.jpg"
    ],
    "shevga": [
        "static/images/showcase/shevga.jpg",
        "dataset_sources/farm_veggies/shevga_curry.jpg"
    ],
    "gavar": [
        "static/images/showcase/gavar.jpg",
        "dataset_sources/farm_veggies/gavar_plant.jpg"
    ],
    "palak": [
        "static/images/showcase/palak.jpg",
        "dataset_sources/farm_veggies/palak_paneer.jpg"
    ],
    "dodka": [
        "static/images/showcase/dodka.jpg",
        "dataset_sources/farm_veggies/dodka_sabzi.jpg"
    ],
    "karle": [
        "static/images/showcase/karle.jpg",
        "dataset_sources/farm_veggies/karle_curry.jpg"
    ],
    "tambada_rassa": [
        "static/images/showcase/tambada_rassa.jpg",
        "dataset_sources/curated_crops/tambada_rassa_bowl.jpg"
    ],
    "pandhra_rassa": [
        "static/images/showcase/pandhra_rassa.jpg",
        "dataset_sources/curated_crops/pandhra_rassa_bowl.jpg"
    ],
    "pithla_bhakri": [
        "static/images/showcase/pithla_bhakri.jpg",
        "dataset_sources/curated_crops/bhakri_rural.jpg"
    ],
    "chapati": [
        "static/images/showcase/chapati.jpg",
        "dataset_sources/curated_crops/chapati_plate.jpg"
    ],
    "kanda": ["static/images/showcase/kanda.jpg"],
    "tomato": ["static/images/showcase/tomato.jpg"],
    "mirchi": ["static/images/showcase/mirchi.jpg"],
    "vada_pav": ["static/images/showcase/vada_pav.jpg"],
    "poha": ["static/images/showcase/poha.jpg"],
    "biryani": ["static/images/showcase/biryani.jpg"],
    "dosa": ["static/images/showcase/dosa.jpg"],
    "idli": ["static/images/showcase/idli.jpg"],
    "samosa": ["static/images/showcase/samosa.jpg"],
    "dal_tadka": ["static/images/showcase/dal_tadka.jpg"],
    "pav_bhaji": ["static/images/showcase/pav_bhaji.jpg"],
    "pizza": ["static/images/showcase/pizza.jpg"],
    "burger": ["static/images/showcase/burger.jpg"]
}

def augment_image(im, idx):
    aug = im.copy()
    if idx == 0:
        return aug

    # Random crop / zoom (especially on food)
    w, h = aug.size
    if idx % 3 == 1:
        crop_pct = random.uniform(0.75, 0.95)
        new_w, new_h = int(w * crop_pct), int(h * crop_pct)
        x1 = random.randint(0, w - new_w)
        y1 = random.randint(0, h - new_h)
        aug = aug.crop((x1, y1, x1 + new_w, y1 + new_h))

    # Lighting / color
    if idx % 4 == 1:
        aug = ImageEnhance.Brightness(aug).enhance(random.uniform(0.8, 1.25))
    elif idx % 4 == 2:
        aug = ImageEnhance.Contrast(aug).enhance(random.uniform(0.85, 1.25))
    elif idx % 4 == 3:
        aug = ImageEnhance.Color(aug).enhance(random.uniform(0.8, 1.3))

    # Mirror
    if idx % 2 == 1:
        aug = ImageOps.mirror(aug)

    return aug

def build_classification_dataset():
    print("=" * 65)
    print("Generating Clean Classification Dataset (dataset_cls)...")
    print("=" * 65)
    shutil.rmtree(CLS_DIR, ignore_errors=True)
    
    train_count = 32
    val_count = 6

    for split, count in [("train", train_count), ("val", val_count)]:
        for cname in FOOD_CLASSES:
            target_dir = CLS_DIR / split / cname
            target_dir.mkdir(parents=True, exist_ok=True)
            
            raw_sources = SOURCES.get(cname, [])
            loaded = []
            for sp in raw_sources:
                p = BASE_DIR / sp
                if p.exists():
                    try:
                        im = Image.open(p).convert("RGB")
                        # Special handling for vertical bowl photos
                        if "upload_2fa" in sp:
                            # Crop the bowl in the upper portion
                            w, h = im.size
                            im = im.crop((int(w * 0.05), int(h * 0.08), int(w * 0.95), int(h * 0.72)))
                        if max(im.size) > 640:
                            im.thumbnail((640, 640), Image.Resampling.LANCZOS)
                        loaded.append(im)
                    except Exception as e:
                        print(f"Error loading {sp}: {e}")

            if not loaded:
                print(f"Warning: No images loaded for {cname}")
                continue

            for i in range(count):
                src_im = loaded[i % len(loaded)]
                aug_im = augment_image(src_im, i)
                aug_im = aug_im.resize((224, 224), Image.Resampling.LANCZOS)
                aug_im.save(target_dir / f"{cname}_{i:03d}.jpg", "JPEG", quality=90)

    print("Classification dataset ready!")

def train_classifier():
    build_classification_dataset()
    print("\nTraining Deep Learning YOLO11-Classifier...")
    model = YOLO("yolo11n-cls.pt")
    
    results = model.train(
        data=str(CLS_DIR),
        epochs=12,
        imgsz=224,
        batch=32,
        device="cpu",
        workers=0,
        project=str(BASE_DIR / "runs" / "classify"),
        name="kolhapuri_food_classifier",
        exist_ok=True,
        verbose=True
    )

    trained_best = Path(results.save_dir) / "weights" / "best.pt"
    dest = MODELS_DIR / "classifier_best.pt"
    if trained_best.exists():
        shutil.copy2(trained_best, dest)
        print(f"\nDeep Classifier trained and saved to {dest}!")
    else:
        last_pt = Path(results.save_dir) / "weights" / "last.pt"
        if last_pt.exists():
            shutil.copy2(last_pt, dest)
            print(f"\nDeep Classifier saved to {dest} (last)!")

if __name__ == "__main__":
    train_classifier()
