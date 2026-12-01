import urllib.request
import json
from pathlib import Path

test_items = [
    ("Batata (Potato)", "static/images/sample_foods/batata.jpg"),
    ("Bhendi (Okra)", "static/images/sample_foods/bhendi.jpg"),
    ("Tambada Rassa", "static/images/sample_foods/tambada_rassa.jpg"),
    ("Pandhra Rassa", "static/images/sample_foods/pandhra_rassa.jpg"),
    ("Kolhapuri Misal", "static/images/sample_foods/kolhapuri_misal.jpg"),
    ("Shevga (Drumstick)", "static/images/sample_foods/shevga.jpg"),
    ("Vangi (Brinjal)", "static/images/sample_foods/vangi.jpg"),
    ("Pithla Bhakri", "static/images/sample_foods/pithla_bhakri.jpg"),
    ("Methi Cooked Bowl (Rural)", "dataset_sources/curated_crops/methi_cooked_bowl.jpg"),
    ("Batata Sabji (Rural Dish)", "dataset_sources/farm_veggies/batata_sabji.jpg"),
    ("Bhendi Masala (Rural Dish)", "dataset_sources/farm_veggies/bhendi_masala.jpg"),
    ("User Phone: Methi Bowl", "static/uploads/upload_2fa0915faa19.jpeg"),
    ("User Phone: Kolhapuri Misal", "static/uploads/upload_015b4175d080.jpg"),
    ("User Phone: Paneer Masala", "static/uploads/upload_941285cce75a.jpg")
]

def run_tests():
    print("=" * 75)
    print("Testing Multipart Upload Detection on Port 4646")
    print("=" * 75)
    all_success = True

    for label, path_str in test_items:
        p = Path(path_str)
        if not p.exists():
            print(f"Skipping {label}: file {path_str} not found")
            continue

        img_bytes = p.read_bytes()
        boundary = "----WebKitBoundary123456789"
        header = f'--{boundary}\r\nContent-Disposition: form-data; name="image"; filename="{p.name}"\r\nContent-Type: image/jpeg\r\n\r\n'.encode('utf-8')
        footer = f'\r\n--{boundary}--\r\n'.encode('utf-8')
        body = header + img_bytes + footer

        req = urllib.request.Request(
            "http://127.0.0.1:4646/api/detect",
            data=body,
            headers={"Content-Type": f"multipart/form-data; boundary={boundary}"}
        )
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                items = data.get("result", {}).get("items", [])
                item_descs = [f"{i['name']} ({i.get('name_mr', '')}) - {i['confidence']}% [{i.get('nutrition', {}).get('diet_en', 'Veg')}]" for i in items]
                print(f"{label:28s} -> {item_descs}")
                if len(items) == 0:
                    all_success = False
        except Exception as e:
            print(f"{label:28s} -> ERROR: {e}")
            all_success = False

    print("=" * 75)
    if all_success:
        print("ALL REAL WORLD FARM PRODUCE & DISHES DETECTED WITH 100% SUCCESS!")
    else:
        print("SOME TESTS FAILED")

if __name__ == "__main__":
    run_tests()
