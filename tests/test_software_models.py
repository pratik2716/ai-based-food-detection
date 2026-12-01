"""
=============================================================================
Software Testing Suite: AI Based Food & Kolhapuri Vegetable Detection
Covers:
  - Unit Testing (Component-level isolation)
  - Integration Testing (Cross-module routing & DB transactions)
  - Functional & System Testing (End-to-End detection workflows)
  - Boundary & Negative Testing (Malformed files, edge limits, invalid IDs)
=============================================================================
"""

import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import unittest
import io
import os
import json
import sqlite3
from PIL import Image

import app as food_app

class UnitAndIntegrationTestSuite(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        food_app.app.config["TESTING"] = True
        food_app.app.config["WTF_CSRF_ENABLED"] = False
        cls.client = food_app.app.test_client()
        cls.base_dir = food_app.BASE_DIR
        cls.sample_foods_dir = cls.base_dir / "static" / "images" / "sample_foods"

    # =========================================================================
    # MODEL 1: UNIT TESTING (Isolated Component Tests)
    # =========================================================================

    def test_unit_1_nutrition_database_integrity(self):
        """Verify bilingual nutrition database contains all 28 classes with Marathi names."""
        db = food_app.load_nutrition_database()
        self.assertGreaterEqual(len(db), 28, "Nutrition database must contain at least 28 items.")

        expected_classes = [
            "vangi", "shevga", "gavar", "bhendi", "methi", "palak", "dodka", "karle",
            "kanda", "batata", "tomato", "mirchi", "kolhapuri_misal", "pithla_bhakri",
            "tambada_rassa", "pandhra_rassa",
            "vada_pav", "poha", "biryani", "dosa", "idli", "samosa", "chapati",
            "dal_tadka", "paneer_masala", "pav_bhaji", "pizza", "burger"
        ]
        for food in expected_classes:
            self.assertIn(food, db, f"Class {food} must be present in nutrition.csv")
            data = db[food]
            self.assertGreater(data["calories"], 0, f"{food} calories must be positive")
            self.assertIn("name_mr", data, f"{food} must have Marathi name")
            self.assertIn("name_en", data, f"{food} must have English name")
            self.assertIn("ingredients_mr", data, f"{food} must have Marathi ingredients")
            self.assertIn("ingredients_en", data, f"{food} must have English ingredients")
            self.assertIn("diet_type", data, f"{food} must have diet_type (veg/non_veg)")
            self.assertIn("diet_mr", data, f"{food} must have Marathi diet label")
            self.assertIn("diet_en", data, f"{food} must have English diet label")
            self.assertTrue(len(data["name_mr"]) > 0, f"{food} Marathi name must not be empty")
            self.assertTrue(len(data["ingredients_mr"]) > 0, f"{food} Marathi ingredients must not be empty")
            self.assertIn(data["diet_type"], ["veg", "non_veg"], f"{food} diet_type must be veg or non_veg")

    def test_unit_2_file_extension_whitelist(self):
        """Verify file extension validator accepts valid images and rejects unauthorized extensions."""
        valid_files = ["vangi.jpg", "shevga.jpeg", "misal.png", "food.webp", "CAPS.JPG"]
        invalid_files = ["script.py", "malware.exe", "document.pdf", "data.json", "no_extension"]

        for f in valid_files:
            self.assertTrue(food_app.is_allowed_file(f), f"Expected {f} to be allowed.")

        for f in invalid_files:
            self.assertFalse(food_app.is_allowed_file(f), f"Expected {f} to be blocked.")

    def test_unit_3_sqlite_schema(self):
        """Verify SQLite database table creation and schema columns."""
        with food_app.get_db() as conn:
            cursor = conn.cursor()
            cursor.execute("PRAGMA table_info(detections);")
            columns = {row["name"]: row["type"] for row in cursor.fetchall()}

        required_cols = [
            "id", "created_at", "original_image", "result_image",
            "items_json", "total_items", "total_calories", "total_protein"
        ]
        for col in required_cols:
            self.assertIn(col, columns, f"Column {col} must exist in detections table.")

    def test_unit_4_yolo_model_loading(self):
        """Verify YOLO model instance is loaded and operational."""
        model = food_app.get_model()
        self.assertIsNotNone(model, "YOLO model instance must not be None.")
        self.assertTrue(hasattr(model, "predict"), "Model must have predict method.")

    # =========================================================================
    # MODEL 2: INTEGRATION TESTING (Route & Controller Verification)
    # =========================================================================

    def test_integration_1_welcome_page(self):
        """Verify Welcome page renders with status 200 and contains Marathi & English elements."""
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        content = response.data.decode("utf-8")
        self.assertIn("वांगी", content)
        self.assertIn("कोल्हापुरी मिसळ", content)
        self.assertIn("शेवगा", content)

    def test_integration_2_detect_scanner_page(self):
        """Verify Detection scanner page renders with high sensitivity auto-active and samples."""
        response = self.client.get("/detect")
        self.assertEqual(response.status_code, 200)
        content = response.data.decode("utf-8")
        self.assertIn("High-Sensitivity", content)
        self.assertIn("Always High", content)
        self.assertIn("Brinjal (वांगी)", content)

    def test_integration_3_foods_guide_page(self):
        """Verify Food Guide page renders all 26 dishes with Marathi & English details."""
        response = self.client.get("/foods")
        self.assertEqual(response.status_code, 200)
        content = response.data.decode("utf-8")
        self.assertIn("Kolhapuri Farm Vegetables", content)
        self.assertIn("वांगी", content)
        self.assertIn("पिठलं भाकरी", content)

    def test_integration_4_history_page(self):
        """Verify History page route redirects to home with info flash as history is disabled."""
        response = self.client.get("/history", follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn("History storage is disabled", response.data.decode("utf-8"))

    # =========================================================================
    # MODEL 3: FUNCTIONAL / SYSTEM TESTING (End-to-End Workflow)
    # =========================================================================

    def test_system_1_detect_kolhapuri_vangi_sample(self):
        """Test full detection flow using Kolhapuri Vangi sample food selection."""
        response = self.client.post("/detect/run", data={
            "sample_food": "vangi.jpg",
            "confidence": "15"
        }, follow_redirects=True)

        self.assertEqual(response.status_code, 200)
        content = response.data.decode("utf-8")
        self.assertIn("Detection Results", content)
        self.assertIn("वांगी", content)
        self.assertIn("वापरलेले साहित्य व घटक", content)
        self.assertIn("Ingredients Mixed in Food", content)
        self.assertIn("शाकाहारी", content)
        self.assertIn("Pure Veg", content)

    def test_system_2_detect_file_upload_workflow(self):
        """Test full detection flow with direct file upload."""
        img = Image.new("RGB", (300, 300), color=(140, 50, 200))
        img_bytes = io.BytesIO()
        img.save(img_bytes, format="JPEG")
        img_bytes.seek(0)

        response = self.client.post("/detect/run", data={
            "image": (img_bytes, "test_upload.jpg"),
            "confidence": "15"
        }, follow_redirects=True)

        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Detection Results", response.data)

    def test_system_3_api_detect_endpoint(self):
        """Test REST API endpoint /api/detect."""
        img = Image.new("RGB", (200, 200), color=(50, 180, 80))
        img_bytes = io.BytesIO()
        img.save(img_bytes, format="PNG")
        img_bytes.seek(0)

        response = self.client.post("/api/detect", data={
            "image": (img_bytes, "api_test.png"),
            "confidence": "0.15"
        })

        self.assertEqual(response.status_code, 200)
        data = json.loads(response.data)
        self.assertTrue(data.get("success"))
        self.assertIn("result", data)
        self.assertIn("result_image", data["result"])

    # =========================================================================
    # MODEL 4: BOUNDARY, EDGE-CASE & NEGATIVE TESTING
    # =========================================================================

    def test_edge_1_empty_submission(self):
        """Verify submitting empty form without file or sample redirects safely."""
        response = self.client.post("/detect/run", data={}, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Please upload a food image", response.data)

    def test_edge_2_invalid_file_extension(self):
        """Verify submitting invalid file extension is blocked."""
        fake_file = io.BytesIO(b"malicious executable content")
        response = self.client.post("/detect/run", data={
            "image": (fake_file, "exploit.exe")
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Invalid file format", response.data)

    def test_edge_3_corrupted_image(self):
        """Verify uploading corrupted image is caught by Pillow verify without crashing."""
        corrupted_bytes = io.BytesIO(b"GIF89a Fake Image Content That Fails Decode")
        response = self.client.post("/detect/run", data={
            "image": (corrupted_bytes, "corrupt.jpg")
        }, follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Corrupted or unreadable", response.data)

    def test_edge_4_nonexistent_result_record(self):
        """Verify accessing result route directly redirects to home."""
        response = self.client.get("/result/9999999", follow_redirects=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"High-Sensitivity", response.data)

    def test_edge_5_delete_and_clear_history(self):
        """Verify history deletion and clearing routes gracefully redirect to home."""
        del_resp = self.client.post("/delete_history/1", follow_redirects=True)
        self.assertEqual(del_resp.status_code, 200)

        clear_resp = self.client.post("/clear_history", follow_redirects=True)
        self.assertEqual(clear_resp.status_code, 200)

if __name__ == "__main__":
    unittest.main(verbosity=2)
