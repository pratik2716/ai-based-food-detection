import os
import requests
from pathlib import Path

# Curated direct public domain / Unsplash food images
FOOD_IMAGE_URLS = {
    "pizza": "https://images.unsplash.com/photo-1513104890138-7c749659a591?w=800&q=80",
    "burger": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?w=800&q=80",
    "french_fries": "https://images.unsplash.com/photo-1573080496219-bb080dd4f877?w=800&q=80",
    "sandwich": "https://images.unsplash.com/photo-1528735602780-2552fd46c7af?w=800&q=80",
    "salad": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=800&q=80",
    "sushi": "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?w=800&q=80",
    "pasta": "https://images.unsplash.com/photo-1551183053-bf91a1d81141?w=800&q=80",
    "rice": "https://images.unsplash.com/photo-1536304993881-ff6e9eefa2a6?w=800&q=80",
    "dosa": "https://images.unsplash.com/photo-1668236543090-82eba5ee5976?w=800&q=80",
    "idli": "https://images.unsplash.com/photo-1589301760014-d929f3979dbc?w=800&q=80",
    "biryani": "https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=800&q=80",
    "samosa": "https://images.unsplash.com/photo-1601050690597-df0568f70950?w=800&q=80"
}

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko)"
}

showcase_dir = Path("static/images/showcase")
sample_dir = Path("static/images/sample_foods")
showcase_dir.mkdir(parents=True, exist_ok=True)
sample_dir.mkdir(parents=True, exist_ok=True)

print("Starting download of curated food images...")

for food, url in FOOD_IMAGE_URLS.items():
    try:
        r = requests.get(url, headers=headers, timeout=15)
        if r.status_code == 200:
            showcase_path = showcase_dir / f"{food}.jpg"
            sample_path = sample_dir / f"{food}.jpg"
            with open(showcase_path, "wb") as f:
                f.write(r.content)
            with open(sample_path, "wb") as f:
                f.write(r.content)
            print(f"Successfully downloaded {food} ({len(r.content)} bytes)")
        else:
            print(f"Failed to download {food}: HTTP {r.status_code}")
    except Exception as e:
        print(f"Error downloading {food}: {e}")

print("Image download process completed.")
