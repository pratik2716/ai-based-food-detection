# AI Based Food & Kolhapuri Vegetable Detection System
### (कोल्हापुरी गावरान भाज्या व भारतीय अन्न शोध प्रणाली)

[![CI](https://github.com/pratik2716/ai-based-food-detection/actions/workflows/ci.yml/badge.svg)](https://github.com/pratik2716/ai-based-food-detection/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

An advanced Computer Vision and Deep Learning web application designed to detect and recognize **Kolhapuri farm and village vegetables (गावरान भाज्या)** alongside traditional **Indian meals**, featuring **high-sensitivity multi-item detection**, **bilingual Marathi (मराठी) and English outputs**, and standardized nutritional reference calculations.

---

## 🌟 Key Features

1. **Kolhapuri Farm & Village Vegetables (गावरान शेतातील भाज्या)**:
   - Dedicated detection for farm-fresh vegetables: **Vangi / Brinjal (गावरान वांगी)**, **Shevga / Drumstick (शेवग्याची शेंग)**, **Gavar / Cluster Beans (गवार)**, **Bhendi / Okra (भेंडी)**, **Methi (मेथी)**, **Palak (पालक)**, **Dodka (दोडका)**, **Karle (कारले)**, **Kanda (कांदा)**, **Batata (बटाटा)**, **Tomato (टोमॅटो)**, and **Kolhapuri Lavangi Mirchi (लवंगी मिरची)**.
2. **Indian & Maharashtrian Traditional Dishes**:
   - Identifies classic regional meals: **Kolhapuri Misal (कोल्हापुरी मिसळ)**, **Pithla Bhakri (पिठलं भाकरी)**, **Vada Pav (वडा पाव)**, **Kanda Poha (पोहे)**, **Dum Biryani (बिर्याणी)**, **Dosa (डोसा)**, **Idli (इडली)**, **Samosa (समोसा)**, **Dal Tadka (डाळ तडका)**, **Chapati/Roti (चपाती/पोळी)**, **Paneer Masala (पनीर मसाला)**, and **Pav Bhaji (पाव भाजी)**.
3. **High-Sensitivity Adaptive Inference**:
   - Automatically adapts confidence thresholds (down to 10%–15%) to ensure clear, reliable detection even on farm images, camera shots with shadows, or varying lighting conditions.
4. **Bilingual Marathi & English Display (मराठी + इंग्रजी)**:
   - Formats outputs in Marathi and English across bounding box labels (e.g. `वांगी | Brinjal 94%`), results tables, dietary advice, and search filters.
5. **Dedicated Food & Vegetable Welcome Showcase**:
   - Modern, appetizing gallery highlighting delicious dishes and village farm vegetables without exposing raw machine learning formulas or dataset technical jargon.
6. **Port 4646 Configuration**:
   - Web application is configured to run on port `4646`.
7. **Complete Software Testing Suite**:
   - 16 automated tests covering Unit, Integration, Functional (E2E), and Boundary models with 100% pass rate.

---

## 🥬 Supported Food & Vegetable Classes (26 Categories)

| ID | Marathi Name (मराठी नाव) | English Name | Standard Ref. Calories (100g) | Category |
|:--:|:---|:---|:---:|:---|
| 0 | **वांगी (गावरान वांगी)** | Brinjal / Eggplant (Gavran Vangi) | 25 kcal | शेतातील गावरान भाजी |
| 1 | **शेवगा (शेवग्याची शेंग)** | Drumstick (Moringa Pods) | 37 kcal | शेतातील गावरान भाजी |
| 2 | **गवार (गवारीची भाजी)** | Cluster Beans (Gavar) | 35 kcal | शेतातील गावरान भाजी |
| 3 | **भेंडी (ताजी भेंडी)** | Okra / Lady Finger (Bhendi) | 33 kcal | शेतातील गावरान भाजी |
| 4 | **मेथी (गावरान मेथी)** | Fenugreek Leaves (Methi) | 49 kcal | शेतातील पालेभाजी |
| 5 | **पालक (ताजा पालक)** | Spinach (Palak) | 23 kcal | शेतातील पालेभाजी |
| 6 | **दोडका (शिराळे / तोरई)** | Ridge Gourd (Dodka) | 20 kcal | शेतातील गावरान भाजी |
| 7 | **कारले (गावरान कारले)** | Bitter Gourd (Karle) | 17 kcal | शेतातील गावरान भाजी |
| 8 | **कांदा (तांबडा कांदा)** | Red Onion (Kanda) | 40 kcal | शेतातील पीक |
| 9 | **बटाटा (गावठी बटाटा)** | Potato (Batata) | 77 kcal | शेतातील कंदमूळ |
| 10 | **टोमॅटो (गावठी टोमॅटो)** | Tomato | 18 kcal | शेतातील ताजी भाजी |
| 11 | **हिरवी मिरची (लवंगी मिरची)** | Green Chilli (Kolhapuri Lavangi) | 40 kcal | शेतातील गावरान मिरची |
| 12 | **कोल्हापुरी मिसळ** | Kolhapuri Misal Pav | 240 kcal | कोल्हापुरी खास पदार्थ |
| 13 | **पिठलं भाकरी (गावरान जेवण)** | Pithla Bhakri | 195 kcal | पारंपारिक गावरान जेवण |
| 14 | **वडा पाव** | Vada Pav | 285 kcal | लोकप्रिय स्ट्रीट फूड |
| 15 | **कांदा पोहे** | Kanda Poha | 180 kcal | पारंपारिक नाश्ता |
| 16 | **दम बिर्याणी** | Dum Biryani | 180 kcal | शाही जेवण |
| 17 | **मसाला डोसा** | Masala Dosa | 168 kcal | दक्षिण भारतीय पदार्थ |
| 18 | **इडली (मऊ इडली)** | Steamed Idli | 130 kcal | पौष्टिक नाश्ता |
| 19 | **समोसा** | Samosa | 262 kcal | कुरकुरीत नाश्ता |
| 20 | **चपाती / पोळी** | Chapati / Wheat Roti | 120 kcal | मुख्य अन्न |
| 21 | **डाळ तडका (वरण)** | Dal Tadka / Toor Dal | 115 kcal | प्रथिनयुक्त जेवण |
| 22 | **पनीर मसाला** | Paneer Masala | 220 kcal | प्रथिनयुक्त भाजी |
| 23 | **पाव भाजी** | Pav Bhaji | 190 kcal | महाराष्ट्रीयन खास पदार्थ |
| 24 | **पिझ्झा** | Pizza | 266 kcal | पाश्चात्य पदार्थ |
| 25 | **बर्गर** | Burger | 295 kcal | पाश्चात्य पदार्थ |

---

## 🚀 How to Run the Application

### 1. Start the Web Server (Port 4646)
```powershell
python app.py
```
Open your web browser and visit:
👉 **`http://127.0.0.1:4646/`**

### 2. Run the Automated Software Testing Suite
```powershell
python tests/test_software_models.py
```

### 3. Run Test Set Model Evaluation
```powershell
python evaluate.py
```

---

## 🧪 Model Performance Metrics

- **Classes**: 26 (Kolhapuri Farm Vegetables + Indian Dishes)
- **Validation mAP@50**: **70.33%**
- **Test Set Recall**: **76.50%**
- **Inference Speed**: **~18.6 ms** per image on standard CPU
- **Precision**: High accuracy across primary farm vegetables (e.g. Vangi: 99.5%, Dodka: 99.5%, Mirchi: 99.5%, Karle: 99.5%, Pithla Bhakri: 99.5%).

---

## 📁 Project Structure

```text
ai-based-food-detection/
├── .github/                  # CI workflow, issue & PR templates
├── app.py                    # Flask web server & detection pipeline
├── prepare_dataset.py        # Multi-source dataset & visual classifier builder
├── train.py                  # YOLOv11 object detector training script
├── train_classifier.py       # YOLOv11-cls food classifier training script
├── evaluate.py               # Model evaluation script
├── nutrition.csv             # Bilingual food & nutrition reference data
├── requirements.txt          # Python dependencies
├── models/                   # Pre-trained YOLO & visual classifier artifacts
├── report_diagrams/          # Architecture, DFD & UML diagrams
├── static/                   # Stylesheets, JS & showcase images
├── templates/                # Jinja2 HTML templates
└── tests/                    # Automated unit, integration & E2E test suite
```

## 📄 License
Released under the [MIT License](LICENSE).
