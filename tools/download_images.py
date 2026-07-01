import urllib.request
import re
import os

products = [
    ("pineapple-refresh", "pineapple_refresh.png"),
    ("glazing-milk", "glazing_milk.png"),
    ("peptide-glazing-fluid", "peptide_glazing_fluid.png"),
    ("barrier-restore-cream", "barrier_restore_cream.png"),
    ("barrier-butter", "barrier_butter.png"),
    ("glazing-mist", "glazing_mist.png"),
    ("peptide-eye-prep", "peptide_eye_prep.png"),
    ("peptide-lip-treatment", "peptide_lip_treatment.png")
]

os.makedirs("static/images", exist_ok=True)

for slug, filename in products:
    url = f"https://www.rhodeskin.com/products/{slug}"
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    try:
        html = urllib.request.urlopen(req).read().decode('utf-8')
        # Find the first image URL that looks like a main product image
        urls = re.findall(r'https://[^"]*cdn/shop/files/[^"]*\.(?:png|webp|jpg)', html)
        if urls:
            img_url = urls[0]
            print(f"Downloading {img_url} to {filename}")
            urllib.request.urlretrieve(img_url, f"static/images/{filename}")
        else:
            print(f"Could not find image for {slug}")
    except Exception as e:
        print(f"Error downloading {slug}: {e}")

