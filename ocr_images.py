#!/usr/bin/env python3
import os
import pytesseract
from PIL import Image
from pathlib import Path

images_dir = Path('/Users/ksti/herohero_scraper/images')
output_file = Path('/Users/ksti/herohero_scraper/extracted_text.txt')

# Get all image files
image_files = sorted([f for f in images_dir.iterdir() if f.suffix.lower() in ['.jpeg', '.jpg', '.png']])

print(f"Processing {len(image_files)} images with OCR...")

all_text = []

for i, img_path in enumerate(image_files, 1):
    try:
        print(f"[{i}/{len(image_files)}] Processing: {img_path.name}")

        # Open image and run OCR with Slovak + Czech languages
        img = Image.open(img_path)
        text = pytesseract.image_to_string(img, lang='slk+ces')

        if text.strip():
            all_text.append(f"=== {img_path.name} ===")
            all_text.append(text.strip())
            all_text.append("")  # Empty line separator

    except Exception as e:
        print(f"Error processing {img_path.name}: {e}")

# Write all extracted text to file
with open(output_file, 'w', encoding='utf-8') as f:
    f.write('\n'.join(all_text))

print(f"\nDone! Extracted text saved to: {output_file}")
print(f"Total images with text: {len([t for t in all_text if t.startswith('===')])}")
