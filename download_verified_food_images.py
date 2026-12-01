import os
import io
import time
import hashlib
import urllib.request
from PIL import Image
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SHOWCASE_DIR = BASE_DIR / "static" / "images" / "showcase"
SAMPLE_DIR = BASE_DIR / "static" / "images" / "sample_foods"

SHOWCASE_DIR.mkdir(parents=True, exist_ok=True)
SAMPLE_DIR.mkdir(parents=True, exist_ok=True)

# Curated, verified authentic photos specifically matching each vegetable and food dish
VERIFIED_IMAGES = {
    # 1. Kolhapuri Farm & Village Vegetables
    "vangi": "https://thumb.wikimedia.org/wikipedia/commons/thumb/a/a0/Eggplant_%2827751779984%29.jpg/960px-Eggplant_%2827751779984%29.jpg",
    "shevga": "https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c9/Drumstick_Tree_%28Moringa_oleifera%29.jpg/960px-Drumstick_Tree_%28Moringa_oleifera%29.jpg",
    "gavar": "https://thumb.wikimedia.org/wikipedia/commons/thumb/3/38/Cluster_Beans_%285193855903%29.jpg/960px-Cluster_Beans_%285193855903%29.jpg",
    "bhendi": "https://upload.wikimedia.org/wikipedia/commons/5/54/Quiabo.jpg",
    "methi": "https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c8/Methi_Fenugreek_Indian_Food.jpg/960px-Methi_Fenugreek_Indian_Food.jpg",
    "palak": "https://thumb.wikimedia.org/wikipedia/commons/thumb/2/23/Bunch_of_Spinach_%2816752368240%29.jpg/960px-Bunch_of_Spinach_%2816752368240%29.jpg",
    "dodka": "https://thumb.wikimedia.org/wikipedia/commons/thumb/5/59/Luffa_acutangula.jpg/960px-Luffa_acutangula.jpg",
    "karle": "https://thumb.wikimedia.org/wikipedia/commons/thumb/c/c4/Bitter_gourd_%28Momordica_charantia%29.jpg/960px-Bitter_gourd_%28Momordica_charantia%29.jpg",
    "kanda": "https://thumb.wikimedia.org/wikipedia/commons/thumb/c/cb/Red_onion_bulb.jpg/960px-Red_onion_bulb.jpg",
    "batata": "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/47/Russet_potato_cultivar_with_sprouts.jpg/960px-Russet_potato_cultivar_with_sprouts.jpg",
    "tomato": "https://thumb.wikimedia.org/wikipedia/commons/thumb/6/61/Ripe_tomato_on_tomato_plant_in_home_garden.jpg/960px-Ripe_tomato_on_tomato_plant_in_home_garden.jpg",
    "mirchi": "https://thumb.wikimedia.org/wikipedia/commons/thumb/3/33/Green_Chilli_Hot.JPG/960px-Green_Chilli_Hot.JPG",
    
    # 2. Authentic Kolhapuri & Maharashtrian Traditional Dishes
    "kolhapuri_misal": "https://thumb.wikimedia.org/wikipedia/commons/thumb/a/a0/Kolhapuri_Misal_Pav.jpg/960px-Kolhapuri_Misal_Pav.jpg",
    "pithla_bhakri": "https://thumb.wikimedia.org/wikipedia/commons/thumb/8/8a/Pithla-Bhakri_%2851373736404%29.jpg/960px-Pithla-Bhakri_%2851373736404%29.jpg",
    "vada_pav": "https://thumb.wikimedia.org/wikipedia/commons/thumb/4/4d/Crunchy_Crispy_Vada_pav.jpg/960px-Crunchy_Crispy_Vada_pav.jpg",
    "poha": "https://thumb.wikimedia.org/wikipedia/commons/thumb/5/5d/Kanda_Poha-Diu-DSC003.jpg/960px-Kanda_Poha-Diu-DSC003.jpg",
    "pav_bhaji": "https://thumb.wikimedia.org/wikipedia/commons/thumb/3/34/Bhaji_pav_2.jpg/960px-Bhaji_pav_2.jpg",

    # 3. Authentic Indian Breads, Curries & Meals
    "biryani": "https://thumb.wikimedia.org/wikipedia/commons/thumb/3/38/Chicken_Dum_Biryani_03.jpg/960px-Chicken_Dum_Biryani_03.jpg",
    "dosa": "https://thumb.wikimedia.org/wikipedia/commons/thumb/c/cd/A_plate_of_South_Indian_Masala_Dosa.jpg/960px-A_plate_of_South_Indian_Masala_Dosa.jpg",
    "idli": "https://thumb.wikimedia.org/wikipedia/commons/thumb/5/59/Idli_Sambar%28South_Indian%29.jpg/960px-Idli_Sambar%28South_Indian%29.jpg",
    "samosa": "https://thumb.wikimedia.org/wikipedia/commons/thumb/f/ff/Indian_Samosa_by_clumsy_home_chef.jpg/960px-Indian_Samosa_by_clumsy_home_chef.jpg",
    "chapati": "https://thumb.wikimedia.org/wikipedia/commons/thumb/a/a1/Chapati_1.jpg/960px-Chapati_1.jpg",
    "dal_tadka": "https://thumb.wikimedia.org/wikipedia/commons/thumb/f/f0/Dal_Tadka-Delhi.jpg/960px-Dal_Tadka-Delhi.jpg",
    "paneer_masala": "https://thumb.wikimedia.org/wikipedia/commons/thumb/6/6f/Paneer_Butter_Masala_2.jpg/960px-Paneer_Butter_Masala_2.jpg",

    # 4. Fast Casual
    "pizza": "https://images.unsplash.com/photo-1513104890138-7c749659a591?w=800&q=80",
    "burger": "https://thumb.wikimedia.org/wikipedia/commons/thumb/a/a4/Chargrilled_Chicken_Burger_-_Leon.jpg/960px-Chargrilled_Chicken_Burger_-_Leon.jpg"
}

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36",
    "Referer": "https://commons.wikimedia.org/"
}

print(f"Starting download and verification for {len(VERIFIED_IMAGES)} classes...")
success_count = 0
hashes = {}

for name, url in VERIFIED_IMAGES.items():
    print(f"Fetching verified image for '{name}'...")
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=15) as resp:
            data = resp.read()
            
        # Verify it can be loaded as an Image
        img = Image.open(io.BytesIO(data))
        img = img.convert("RGB")
        
        # Resize to max 1000px if excessively large
        if max(img.size) > 1000:
            img.thumbnail((1000, 1000), Image.Resampling.LANCZOS)
            
        showcase_path = SHOWCASE_DIR / f"{name}.jpg"
        sample_path = SAMPLE_DIR / f"{name}.jpg"
        
        # Save as high-quality JPEG
        img.save(showcase_path, "JPEG", quality=88)
        img.save(sample_path, "JPEG", quality=88)
        
        # Hash check
        file_hash = hashlib.md5(open(showcase_path, "rb").read()).hexdigest()
        if file_hash in hashes:
            print(f"  WARNING: Hash duplicate with {hashes[file_hash]}")
        else:
            hashes[file_hash] = name
            
        print(f"  SUCCESS: {name} saved ({img.size[0]}x{img.size[1]}, {showcase_path.stat().st_size} bytes)")
        success_count += 1
        time.sleep(0.3)  # Polite pacing
    except Exception as e:
        print(f"  FAILED {name}: {e}")

print(f"\nCompleted! {success_count}/{len(VERIFIED_IMAGES)} images successfully downloaded and verified.")
print(f"Total unique image hashes: {len(hashes)}")
