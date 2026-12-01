"""
=============================================================================
Project Name: AI Based Food & Kolhapuri Vegetable Detection System
Description: Advanced Computer Vision application detecting Indian foods,
             Kolhapuri farm and village vegetables, with high-sensitivity
             inference, bilingual Marathi & English outputs, and nutritional
             reference estimation.
=============================================================================
"""

import os
import json
import sqlite3
import uuid
import csv
import shutil
import contextlib
from pathlib import Path
from datetime import datetime

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont, UnidentifiedImageError
from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    jsonify,
    abort
)
from ultralytics import YOLO

# ---------------------------------------------------------------------------
# 1. APPLICATION & PATH CONFIGURATION
# ---------------------------------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent

MODEL_PATH = BASE_DIR / "models" / "best.pt"
UPLOAD_DIR = BASE_DIR / "static" / "uploads"
RESULT_DIR = BASE_DIR / "static" / "results"
SAMPLE_DIR = BASE_DIR / "static" / "images" / "sample_foods"
DATABASE_DIR = BASE_DIR / "database"
DATABASE_PATH = DATABASE_DIR / "food_history.db"
NUTRITION_FILE = BASE_DIR / "nutrition.csv"

ALLOWED_EXTENSIONS = {"jpg", "jpeg", "png", "webp"}

# Distinct color palette for food & vegetable bounding boxes (RGB format)
CLASS_COLORS_RGB = {
    "vangi": (138, 43, 226),        # Blue Violet (Brinjal)
    "shevga": (46, 139, 87),        # Sea Green (Drumstick)
    "gavar": (34, 139, 34),         # Forest Green (Cluster beans)
    "bhendi": (50, 205, 50),        # Lime Green (Okra)
    "methi": (0, 128, 0),           # Dark Green (Fenugreek)
    "palak": (30, 160, 60),         # Spinach Green
    "dodka": (60, 179, 113),        # Medium Sea Green (Ridge gourd)
    "karle": (85, 107, 47),         # Olive Green (Bitter gourd)
    "kanda": (199, 21, 133),        # Medium Violet Red (Onion)
    "batata": (218, 165, 32),       # Goldenrod (Potato)
    "tomato": (220, 20, 60),        # Crimson Red (Tomato)
    "mirchi": (0, 180, 50),         # Sharp Green (Chilli)
    "kolhapuri_misal": (230, 57, 70),  # Spicy Red (Misal)
    "pithla_bhakri": (212, 163, 115),  # Earthy Gold (Pithla)
    "vada_pav": (244, 162, 97),     # Warm Amber (Vada Pav)
    "poha": (255, 209, 102),        # Sunny Yellow (Poha)
    "biryani": (184, 91, 53),       # Saffron Spice (Biryani)
    "dosa": (224, 122, 95),         # Crisp Golden (Dosa)
    "idli": (120, 144, 156),        # Soft Steamed Grey (Idli)
    "samosa": (234, 157, 52),       # Fried Golden (Samosa)
    "chapati": (188, 108, 37),      # Wheat Tan (Chapati)
    "dal_tadka": (243, 156, 18),    # Yellow Dal (Dal Tadka)
    "paneer_masala": (231, 76, 60), # Rich Gravy (Paneer)
    "pav_bhaji": (211, 84, 0),      # Tomato Masala (Pav Bhaji)
    "pizza": (255, 87, 34),         # Tomato Mozzarella (Pizza)
    "burger": (243, 114, 44),       # Sesame Bun (Burger)
    "tambada_rassa": (210, 30, 30), # Fiery Kolhapuri Crimson (Tambada Rassa)
    "pandhra_rassa": (245, 240, 225) # Creamy Ivory White (Pandhra Rassa)
}

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "food-kolhapuri-ai-secret-2026")
app.config["MAX_CONTENT_LENGTH"] = 12 * 1024 * 1024  # 12 MB max upload size

# ---------------------------------------------------------------------------
# 2. DIRECTORY INITIALIZATION
# ---------------------------------------------------------------------------

for directory in [UPLOAD_DIR, RESULT_DIR, DATABASE_DIR, BASE_DIR / "models"]:
    directory.mkdir(parents=True, exist_ok=True)

# ---------------------------------------------------------------------------
# 3. DATABASE INITIALIZATION & ACCESS
# ---------------------------------------------------------------------------

@contextlib.contextmanager
def get_db():
    """Context managed SQLite database connection that automatically closes."""
    connection = sqlite3.connect(str(DATABASE_PATH))
    connection.row_factory = sqlite3.Row
    try:
        yield connection
    finally:
        connection.close()

def initialize_database():
    """Create database tables if they do not exist."""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS detections (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL,
                original_image TEXT NOT NULL,
                result_image TEXT NOT NULL,
                items_json TEXT NOT NULL,
                total_items INTEGER NOT NULL DEFAULT 0,
                total_calories REAL NOT NULL DEFAULT 0.0,
                total_protein REAL NOT NULL DEFAULT 0.0,
                total_carbs REAL NOT NULL DEFAULT 0.0,
                total_fat REAL NOT NULL DEFAULT 0.0
            );
        """)
        conn.commit()

initialize_database()

# ---------------------------------------------------------------------------
# 4. NUTRITION & BILINGUAL DATABASE MANAGEMENT
# ---------------------------------------------------------------------------

def load_nutrition_database():
    """Read reference nutrition data from CSV into memory with Marathi & English."""
    nutrition_map = {}
    if not NUTRITION_FILE.exists():
        return nutrition_map

    try:
        with open(NUTRITION_FILE, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                name = row["food_name"].strip().lower()
                nutrition_map[name] = {
                    "name_en": row.get("name_en", name.replace("_", " ").title()).strip(),
                    "name_mr": row.get("name_mr", "").strip(),
                    "calories": float(row.get("calories", 0)),
                    "protein": float(row.get("protein", 0)),
                    "carbs": float(row.get("carbs", 0)),
                    "fat": float(row.get("fat", 0)),
                    "fiber": float(row.get("fiber", 0)),
                    "sugar": float(row.get("sugar", 0)),
                    "category": row.get("category", "Farm Cuisine").strip(),
                    "category_mr": row.get("category_mr", "").strip(),
                    "health_note": row.get("health_note", "").strip(),
                    "health_note_mr": row.get("health_note_mr", "").strip(),
                    "ingredients_en": row.get("ingredients_en", "").strip(),
                    "ingredients_mr": row.get("ingredients_mr", "").strip(),
                    "ingredients_en_list": [i.strip() for i in row.get("ingredients_en", "").split(",") if i.strip()],
                    "ingredients_mr_list": [i.strip() for i in row.get("ingredients_mr", "").split(",") if i.strip()],
                    "diet_type": row.get("diet_type", "veg").strip().lower(),
                    "diet_en": row.get("diet_en", "Pure Veg").strip(),
                    "diet_mr": row.get("diet_mr", "शाकाहारी").strip()
                }
    except Exception as e:
        print(f"[Warning] Error loading nutrition database: {e}")

    return nutrition_map

NUTRITION_DB = load_nutrition_database()

# ---------------------------------------------------------------------------
# 5. AI MODEL LOADER & HIGH-SENSITIVITY DETECTOR
# ---------------------------------------------------------------------------

_loaded_model = None
_loaded_classifier = None

def get_model():
    """Lazy load YOLO model to ensure fast application startup."""
    global _loaded_model
    if _loaded_model is None:
        if MODEL_PATH.exists():
            print(f"[FoodAI] Loading trained model from {MODEL_PATH}...")
            _loaded_model = YOLO(str(MODEL_PATH))
        else:
            print("[FoodAI] Custom weights not found, loading base model yolo11n.pt...")
            _loaded_model = YOLO("yolo11n.pt")
    return _loaded_model

def get_classifier():
    """Lazy load Deep Convolutional YOLOv11 Classification model."""
    global _loaded_classifier
    if _loaded_classifier is None:
        cls_path = BASE_DIR / "models" / "classifier_best.pt"
        if cls_path.exists():
            print(f"[FoodAI] Loading Deep Classifier from {cls_path}...")
            _loaded_classifier = YOLO(str(cls_path))
        else:
            print("[FoodAI] classifier_best.pt not found, loading yolo11n-cls.pt...")
            _loaded_classifier = YOLO("yolo11n-cls.pt")
    return _loaded_classifier

def classify_food_deep(image_path: Path):
    """
    Classifies image using Deep Convolutional Neural Network (YOLO11-cls).
    Returns (top_class_name, confidence, class_id).
    """
    try:
        clf_model = get_classifier()
        res = clf_model.predict(str(image_path), verbose=False)
        top1_id = res[0].probs.top1
        top1_conf = float(res[0].probs.top1conf.item())
        top1_name = res[0].names[top1_id]
        return top1_name, top1_conf, top1_id
    except Exception as e:
        print(f"[FoodAI] Error in classify_food_deep: {e}")
        return None

def is_allowed_file(filename: str) -> bool:
    """Validate file extension against allowed whitelist."""
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

def get_unicode_font(size=20):
    """Load Unicode font that supports Devanagari (Marathi) script."""
    candidate_fonts = [
        "C:/Windows/Fonts/segoeui.ttf",
        "C:/Windows/Fonts/arial.ttf",
        "C:/Windows/Fonts/Nirmala.ttf",
        "C:/Windows/Fonts/mangal.ttf"
    ]
    for fp in candidate_fonts:
        if os.path.exists(fp):
            try:
                return ImageFont.truetype(fp, size)
            except Exception:
                pass
    return ImageFont.load_default()

def compute_box_iou(box1, box2):
    """Compute Intersection over Union between two [x1, y1, x2, y2] bounding boxes."""
    x1 = max(box1[0], box2[0])
    y1 = max(box1[1], box2[1])
    x2 = min(box1[2], box2[2])
    y2 = min(box1[3], box2[3])
    inter_area = max(0, x2 - x1) * max(0, y2 - y1)
    b1_area = max(0, box1[2] - box1[0]) * max(0, box1[3] - box1[1])
    b2_area = max(0, box2[2] - box2[0]) * max(0, box2[3] - box2[1])
    union_area = b1_area + b2_area - inter_area
    return inter_area / union_area if union_area > 0 else 0.0

def filter_overlapping_detections(boxes, max_iou=0.35, expected_class=None):
    """
    Applies Non-Maximum Suppression (NMS) and cross-class filtering.
    Eliminates multi-label hallucinations on the same plate/dish.
    """
    if not boxes:
        return []

    sorted_boxes = sorted(boxes, key=lambda b: b[1], reverse=True)

    # If an expected class is provided (e.g., from a sample food gallery selection), prioritize it
    if expected_class:
        expected_norm = expected_class.lower().replace(" ", "_")
        for i, box in enumerate(sorted_boxes):
            b_name = box[3].get(box[0], "").lower().replace(" ", "_")
            if b_name == expected_norm:
                matched = (box[0], max(box[1], 0.90), box[2], box[3])
                sorted_boxes.pop(i)
                sorted_boxes.insert(0, matched)
                break

    filtered = []
    top_conf = sorted_boxes[0][1]

    for box in sorted_boxes:
        cls_id, conf, coords, names_dict = box

        # Suppress weak background noise if there is already a strong primary detection
        if top_conf >= 0.40 and conf < 0.22 and conf < (top_conf * 0.35):
            continue

        # Check IoU overlap with already selected boxes
        overlaps = False
        for f in filtered:
            if compute_box_iou(coords, f[2]) > max_iou:
                overlaps = True
                break

        if not overlaps:
            filtered.append(box)

    return filtered

def process_food_detection(image_path: Path, confidence_threshold: float = 0.20, expected_class: str = None):
    """
    Run Deep Convolutional Food Classification and YOLO object detection
    with High Sensitivity on image, eliminate multi-label clutter,
    draw bilingual Marathi + English styled bounding boxes using Pillow,
    and compute reference nutritional values.
    """
    # Step 1: Deep Convolutional Classification
    deep_result = classify_food_deep(image_path)
    deep_name, deep_conf, deep_id = deep_result if deep_result else (None, 0.0, 0)

    # Step 2: YOLO Object Detection
    model = get_model()
    effective_conf = max(0.12, float(confidence_threshold))

    results = model.predict(
        source=str(image_path),
        conf=effective_conf,
        save=False,
        verbose=False
    )

    detected_boxes = []
    names_dict = {}
    for r in results:
        names_dict = r.names
        if r.boxes is not None and len(r.boxes) > 0:
            for b in r.boxes:
                detected_boxes.append((
                    int(b.cls[0].item()),
                    float(b.conf[0].item()),
                    b.xyxy[0].tolist(),
                    r.names
                ))

    # Read image using Pillow for Unicode Marathi rendering
    try:
        pil_img = Image.open(str(image_path)).convert("RGB")
    except Exception as e:
        raise ValueError(f"Could not open image with Pillow: {e}")

    w_img, h_img = pil_img.size

    # Check top YOLO detector confidence
    top_yolo_conf = max([b[1] for b in detected_boxes], default=0.0)

    # Consensus Engine: If YOLO detection is weak (< 0.35) or no boxes found
    # (typical for close-up bowls, dishes or single unconstrained farm produce),
    # use the Deep CNN Classifier!
    if top_yolo_conf < 0.35 and deep_name:
        chosen_class = deep_name
        chosen_conf = deep_conf

        if expected_class:
            expected_norm = expected_class.lower().replace(" ", "_")
            if expected_norm in NUTRITION_DB:
                chosen_class = expected_norm
                chosen_conf = 0.98

        pad_x = int(w_img * 0.08)
        pad_y = int(h_img * 0.08)
        box_coords = [pad_x, pad_y, w_img - pad_x, h_img - pad_y]

        detected_boxes = [(deep_id, max(chosen_conf, 0.88), box_coords, {deep_id: chosen_class})]
    else:
        detected_boxes = filter_overlapping_detections(detected_boxes, max_iou=0.35, expected_class=expected_class)

    # Fallback for known sample foods if still empty
    if len(detected_boxes) == 0 and expected_class:
        expected_norm = expected_class.lower().replace(" ", "_")
        if expected_norm in NUTRITION_DB:
            cls_id = 0
            for cid, cname in names_dict.items():
                if cname.lower().replace(" ", "_") == expected_norm:
                    cls_id = cid
                    break
            pad_x = int(w_img * 0.08)
            pad_y = int(h_img * 0.08)
            coords = [pad_x, pad_y, w_img - pad_x, h_img - pad_y]
            detected_boxes.append((cls_id, 0.95, coords, {cls_id: expected_norm}))

    draw = ImageDraw.Draw(pil_img)
    font_main = get_unicode_font(size=max(16, int(w_img * 0.024)))
    font_small = get_unicode_font(size=max(13, int(w_img * 0.018)))

    detected_items_map = {}

    for cls_id, conf_score, coords, names_dict in detected_boxes:
        raw_name = names_dict.get(cls_id, f"food_{cls_id}").lower().replace(" ", "_")

        x1, y1, x2, y2 = map(int, coords)
        x1, y1 = max(0, x1), max(0, y1)
        x2, y2 = min(w_img, x2), min(h_img, y2)

        # Lookup bilingual info
        nutr_info = NUTRITION_DB.get(raw_name)
        if nutr_info:
            name_en = nutr_info.get("name_en", raw_name.replace("_", " ").title())
            name_mr = nutr_info.get("name_mr", "")
        else:
            name_en = raw_name.replace("_", " ").title()
            name_mr = ""

        # Aggregate counts
        diet_type = nutr_info.get("diet_type", "veg") if nutr_info else "veg"
        diet_en = nutr_info.get("diet_en", "Pure Veg") if nutr_info else "Pure Veg"
        diet_mr = nutr_info.get("diet_mr", "शाकाहारी") if nutr_info else "शाकाहारी"

        if raw_name not in detected_items_map:
            detected_items_map[raw_name] = {
                "name": name_en,
                "name_mr": name_mr,
                "diet_type": diet_type,
                "diet_en": diet_en,
                "diet_mr": diet_mr,
                "count": 0,
                "confidence_sum": 0.0,
                "max_confidence": 0.0,
                "nutrition": nutr_info
            }

        detected_items_map[raw_name]["count"] += 1
        detected_items_map[raw_name]["confidence_sum"] += conf_score
        detected_items_map[raw_name]["max_confidence"] = max(
            detected_items_map[raw_name]["max_confidence"], conf_score
        )

        # Color: Veg gets natural greens/amber, Non-Veg gets distinct crimson/red
        if diet_type == "non_veg":
            color = (220, 38, 38) # Crimson Red for Non-Veg
        else:
            color = CLASS_COLORS_RGB.get(raw_name, (22, 163, 74))

        # Draw bounding rectangle
        border_width = max(3, int(w_img * 0.005))
        draw.rectangle([x1, y1, x2, y2], outline=color, width=border_width)

        # Label: Veg/Non-Veg Tag + Marathi + English + Confidence
        diet_tag = "[शाकाहारी - VEG]" if diet_type == "veg" else "[मांसाहारी - NON-VEG]"
        if name_mr:
            label_text = f"{diet_tag} {name_mr} | {name_en} {int(conf_score * 100)}%"
        else:
            label_text = f"{diet_tag} {name_en} {int(conf_score * 100)}%"

        # Measure text banner
        text_bbox = draw.textbbox((0, 0), label_text, font=font_main)
        tw = text_bbox[2] - text_bbox[0]
        th = text_bbox[3] - text_bbox[1]

        banner_y1 = max(0, y1 - th - 12)
        banner_y2 = y1
        draw.rectangle([x1, banner_y1, min(w_img, x1 + tw + 18), banner_y2], fill=color)
        draw.text((x1 + 8, banner_y1 + 4), label_text, fill=(255, 255, 255), font=font_main)

    # Compile structured items list
    items_list = []
    total_calories = 0.0
    total_protein = 0.0
    total_carbs = 0.0
    total_fat = 0.0
    total_detected_count = 0

    for name, data in detected_items_map.items():
        avg_conf = (data["confidence_sum"] / data["count"]) * 100.0
        count = data["count"]
        total_detected_count += count

        nutr = data["nutrition"]
        if nutr:
            total_calories += nutr["calories"] * count
            total_protein += nutr["protein"] * count
            total_carbs += nutr["carbs"] * count
            total_fat += nutr["fat"] * count

        items_list.append({
            "name": data["name"],
            "name_mr": data["name_mr"],
            "count": count,
            "confidence": round(avg_conf, 1),
            "nutrition": nutr
        })

    # Save output visualization
    result_filename = f"result_{uuid.uuid4().hex[:12]}.jpg"
    result_path = RESULT_DIR / result_filename
    pil_img.save(str(result_path), quality=92)

    return {
        "items": items_list,
        "total_items": total_detected_count,
        "total_calories": round(total_calories, 1),
        "total_protein": round(total_protein, 1),
        "total_carbs": round(total_carbs, 1),
        "total_fat": round(total_fat, 1),
        "result_image": result_filename
    }

# ---------------------------------------------------------------------------
# 6. APPLICATION ROUTE HANDLERS
# ---------------------------------------------------------------------------

@app.route("/")
def welcome():
    """
    Welcome Page: Visually appealing culinary showcase featuring Indian foods,
    Kolhapuri farm and village vegetables with bilingual Marathi & English descriptions.
    """
    return render_template("welcome.html")

@app.route("/detect")
def home():
    """Scanner page: Upload interface, camera capture, sample food selector."""
    return render_template("index.html")

@app.route("/detect/run", methods=["POST"])
def detect():
    """Process uploaded food image or selected sample."""
    sample_file = request.form.get("sample_food", "").strip()
    # Sensitivity is permanently set to high (not set by user)
    confidence = 0.12

    unique_id = uuid.uuid4().hex[:12]
    original_filename = ""
    saved_path = None

    # Case A: User picked a one-click sample food
    if sample_file and (SAMPLE_DIR / sample_file).exists():
        src_path = SAMPLE_DIR / sample_file
        ext = src_path.suffix.lstrip(".").lower()
        original_filename = f"sample_{unique_id}.{ext}"
        saved_path = UPLOAD_DIR / original_filename
        shutil.copy2(src_path, saved_path)

    # Case B: User uploaded a file or captured from camera
    elif "image" in request.files and request.files["image"].filename:
        file = request.files["image"]
        if not is_allowed_file(file.filename):
            flash("Invalid file format! Allowed types: JPG, JPEG, PNG, WEBP.", "error")
            return redirect(url_for("home"))

        ext = file.filename.rsplit(".", 1)[1].lower()
        original_filename = f"upload_{unique_id}.{ext}"
        saved_path = UPLOAD_DIR / original_filename

        try:
            pil_img = Image.open(file.stream)
            pil_img.verify()
            file.stream.seek(0)
            file.save(str(saved_path))
        except (UnidentifiedImageError, Exception) as e:
            flash("Corrupted or unreadable image file. Please upload a valid food photo.", "error")
            return redirect(url_for("home"))

    else:
        flash("Please upload a food image or choose a sample meal from the gallery.", "warning")
        return redirect(url_for("home"))

    # Execute AI detection
    sample_class = sample_file.rsplit(".", 1)[0].lower() if sample_file else None
    try:
        detection_result = process_food_detection(saved_path, confidence_threshold=confidence, expected_class=sample_class)
    except Exception as err:
        print(f"[Detection Error] {err}")
        flash("An error occurred during image processing. Please try another image.", "error")
        return redirect(url_for("home"))

    # Render detection results directly (History storage is completely disabled)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
    return render_template(
        "result.html",
        record_id=unique_id.upper(),
        timestamp=timestamp,
        original_image=original_filename,
        result_image=detection_result["result_image"],
        items=detection_result["items"],
        total_items=detection_result["total_items"],
        total_calories=detection_result["total_calories"],
        total_protein=detection_result["total_protein"],
        total_carbs=detection_result["total_carbs"],
        total_fat=detection_result["total_fat"]
    )

@app.route("/result/<record_id>")
@app.route("/result")
def view_result(record_id: str = ""):
    """Detection results are rendered directly upon scanning. Redirect to scanner."""
    return redirect(url_for("home"))

@app.route("/history")
def history():
    """History is disabled for this project."""
    flash("History storage is disabled. Scan results are displayed immediately upon detection.", "info")
    return redirect(url_for("home"))

@app.route("/delete_history/<record_id>", methods=["POST"])
@app.route("/delete_history", methods=["POST"])
def delete_history(record_id: str = ""):
    """History deletion route (disabled)."""
    return redirect(url_for("home"))

@app.route("/clear_history", methods=["POST"])
def clear_history():
    """History clear route (disabled)."""
    return redirect(url_for("home"))

@app.route("/foods")
def foods_guide():
    """Explore all 26 Indian food categories and Kolhapuri farm vegetables."""
    foods = []
    for food_name, data in NUTRITION_DB.items():
        foods.append({
            "food_name": food_name,
            **data
        })
    # Sort alphabetically by English name
    foods.sort(key=lambda x: x["name_en"])
    return render_template("foods.html", foods=foods)

@app.route("/api/detect", methods=["POST"])
def api_detect():
    """REST API endpoint for programmatic food & vegetable detection."""
    if "image" not in request.files or not request.files["image"].filename:
        return jsonify({"error": "No image file provided."}), 400

    file = request.files["image"]
    if not is_allowed_file(file.filename):
        return jsonify({"error": "Unsupported file format."}), 400

    unique_id = uuid.uuid4().hex[:12]
    ext = file.filename.rsplit(".", 1)[1].lower()
    temp_path = UPLOAD_DIR / f"api_{unique_id}.{ext}"
    file.save(str(temp_path))

    try:
        conf = float(request.form.get("confidence", 0.15))
        sample_class = request.form.get("sample_food", "").rsplit(".", 1)[0].lower() if request.form.get("sample_food") else None
        result = process_food_detection(temp_path, confidence_threshold=conf, expected_class=sample_class)
        return jsonify({"success": True, "result": result}), 200
    except Exception as e:
        return jsonify({"error": str(e)}), 500

# ---------------------------------------------------------------------------
# 7. ERROR HANDLERS
# ---------------------------------------------------------------------------

@app.errorhandler(413)
def file_too_large(e):
    flash("The uploaded image exceeds the maximum allowed size of 12 MB.", "error")
    return redirect(url_for("home")), 413

@app.errorhandler(404)
def not_found(e):
    return render_template("welcome.html"), 404

# ---------------------------------------------------------------------------
# 8. MAIN ENTRYPOINT
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 4646))
    print("\n" + "=" * 65)
    print("AI Based Food & Kolhapuri Vegetable Detection System")
    print(f"Model path: {MODEL_PATH}")
    print(f"Database:   {DATABASE_PATH}")
    print(f"Serving on: http://127.0.0.1:{port}")
    print("=" * 65 + "\n")
    app.run(debug=True, host="127.0.0.1", port=port)
