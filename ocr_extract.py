#!/usr/bin/env python3
import os
import pytesseract
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
import sys

def ocr_image(filepath):
    try:
        img = Image.open(filepath)
        text = pytesseract.image_to_string(img, lang='slk+ces')
        return text.strip()
    except Exception as e:
        return f"[ERROR {filepath}: {e}]"

images_dir = "images"
files = sorted([f for f in os.listdir(images_dir) if f.endswith(('.jpeg', '.jpg', '.png'))])
print(f"OCR pre {len(files)} obrazkov...", file=sys.stderr)

all_text = []
with ThreadPoolExecutor(max_workers=8) as executor:
    results = list(executor.map(lambda f: ocr_image(f"{images_dir}/{f}"), files))

for i, (f, text) in enumerate(zip(files, results)):
    if text and not text.startswith("[ERROR"):
        all_text.append(f"=== {f} ===\n{text}\n")
    if (i+1) % 100 == 0:
        print(f"Spracovanych: {i+1}/{len(files)}", file=sys.stderr)

with open("extracted_text.txt", "w") as out:
    out.write("\n".join(all_text))

print(f"Hotovo! Extrahovany text ulozeny do extracted_text.txt", file=sys.stderr)
print(f"Celkovo {len(all_text)} obrazkov s textom", file=sys.stderr)
