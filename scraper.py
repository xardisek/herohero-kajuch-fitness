#!/usr/bin/env python3
"""
Hero Hero Scraper - Downloads images and extracts text via OCR
"""

import os
import json
import requests
import base64
from pathlib import Path
from openai import OpenAI

# Configuration
IMAGES_DIR = Path(__file__).parent / "images"
OUTPUT_DIR = Path(__file__).parent / "output"
DATA_FILE = Path(__file__).parent / "collected_data.json"

def download_images(data: dict) -> list:
    """Download all images from collected data"""
    IMAGES_DIR.mkdir(exist_ok=True)
    downloaded = []

    for post in data.get("posts", []):
        post_title = post.get("title", "unknown")
        post_id = post.get("id", "unknown")

        for idx, img_url in enumerate(post.get("images", [])):
            # Create filename
            safe_title = "".join(c if c.isalnum() else "_" for c in post_title[:30])
            filename = f"{safe_title}_{post_id}_{idx:02d}.png"
            filepath = IMAGES_DIR / filename

            if filepath.exists():
                print(f"  [SKIP] {filename} already exists")
                downloaded.append({
                    "filepath": str(filepath),
                    "post_title": post_title,
                    "post_id": post_id,
                    "image_index": idx
                })
                continue

            try:
                # Download image
                response = requests.get(img_url, timeout=30)
                response.raise_for_status()

                filepath.write_bytes(response.content)
                print(f"  [OK] {filename}")

                downloaded.append({
                    "filepath": str(filepath),
                    "post_title": post_title,
                    "post_id": post_id,
                    "image_index": idx
                })
            except Exception as e:
                print(f"  [ERROR] {filename}: {e}")

    return downloaded


def ocr_image_gpt4(filepath: str, client: OpenAI) -> str:
    """Extract text from image using GPT-4 Vision"""
    with open(filepath, "rb") as f:
        image_data = base64.b64encode(f.read()).decode("utf-8")

    # Determine media type
    ext = Path(filepath).suffix.lower()
    media_type = "image/png" if ext == ".png" else "image/jpeg"

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": "Extract ALL text from this image. Return ONLY the text content, preserving the structure and formatting as much as possible. If there are numbered points, keep the numbers. The text is in Slovak language about fitness/exercise science."
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:{media_type};base64,{image_data}"
                        }
                    }
                ]
            }
        ],
        max_tokens=4096
    )

    return response.choices[0].message.content


def process_images_ocr(downloaded: list, use_gpt4: bool = True) -> list:
    """Run OCR on all downloaded images"""
    results = []

    if use_gpt4:
        client = OpenAI()  # Uses OPENAI_API_KEY env var

    for idx, item in enumerate(downloaded):
        filepath = item["filepath"]
        print(f"[{idx+1}/{len(downloaded)}] OCR: {Path(filepath).name}")

        try:
            if use_gpt4:
                text = ocr_image_gpt4(filepath, client)
            else:
                # Fallback to tesseract if needed
                import pytesseract
                from PIL import Image
                text = pytesseract.image_to_string(Image.open(filepath), lang='slk+eng')

            results.append({
                **item,
                "text": text
            })
            print(f"  -> Extracted {len(text)} chars")
        except Exception as e:
            print(f"  [ERROR] {e}")
            results.append({
                **item,
                "text": f"[OCR ERROR: {e}]"
            })

    return results


def combine_to_text_file(results: list, output_file: str = None):
    """Combine all OCR results into a single text file"""
    OUTPUT_DIR.mkdir(exist_ok=True)

    if output_file is None:
        output_file = OUTPUT_DIR / "david_kajuch_knowledge_base.txt"

    # Group by post
    posts = {}
    for item in results:
        post_id = item["post_id"]
        if post_id not in posts:
            posts[post_id] = {
                "title": item["post_title"],
                "texts": []
            }
        posts[post_id]["texts"].append((item["image_index"], item["text"]))

    # Sort texts within each post by image index
    for post_id in posts:
        posts[post_id]["texts"].sort(key=lambda x: x[0])

    # Write to file
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("=" * 80 + "\n")
        f.write("DAVID KAJUCH - SCIENCE-BASED FITNESS KNOWLEDGE BASE\n")
        f.write("Extracted from Hero Hero\n")
        f.write("=" * 80 + "\n\n")

        for post_id, post_data in posts.items():
            f.write("\n" + "=" * 80 + "\n")
            f.write(f"POST: {post_data['title']}\n")
            f.write("=" * 80 + "\n\n")

            for idx, text in post_data["texts"]:
                f.write(f"--- Slide {idx + 1} ---\n")
                f.write(text + "\n\n")

    print(f"\nSaved to: {output_file}")
    return str(output_file)


def main():
    """Main entry point"""
    import argparse
    parser = argparse.ArgumentParser(description="Hero Hero Scraper")
    parser.add_argument("--download", action="store_true", help="Download images")
    parser.add_argument("--ocr", action="store_true", help="Run OCR on images")
    parser.add_argument("--combine", action="store_true", help="Combine to text file")
    parser.add_argument("--all", action="store_true", help="Run all steps")
    parser.add_argument("--tesseract", action="store_true", help="Use Tesseract instead of GPT-4")
    args = parser.parse_args()

    if args.all:
        args.download = args.ocr = args.combine = True

    if not any([args.download, args.ocr, args.combine]):
        parser.print_help()
        return

    # Load collected data
    if not DATA_FILE.exists():
        print(f"Error: {DATA_FILE} not found. Run the browser collection first.")
        return

    with open(DATA_FILE) as f:
        data = json.load(f)

    print(f"Loaded {len(data.get('posts', []))} posts")

    downloaded = []
    results = []

    if args.download:
        print("\n=== DOWNLOADING IMAGES ===")
        downloaded = download_images(data)
        print(f"\nDownloaded {len(downloaded)} images")

        # Save download manifest
        with open(OUTPUT_DIR / "downloaded.json", "w") as f:
            json.dump(downloaded, f, indent=2, ensure_ascii=False)

    if args.ocr:
        print("\n=== RUNNING OCR ===")

        # Load downloaded manifest if not from previous step
        if not downloaded:
            manifest_file = OUTPUT_DIR / "downloaded.json"
            if manifest_file.exists():
                with open(manifest_file) as f:
                    downloaded = json.load(f)
            else:
                print("No downloaded images manifest. Run --download first.")
                return

        results = process_images_ocr(downloaded, use_gpt4=not args.tesseract)

        # Save OCR results
        with open(OUTPUT_DIR / "ocr_results.json", "w") as f:
            json.dump(results, f, indent=2, ensure_ascii=False)

    if args.combine:
        print("\n=== COMBINING TO TEXT FILE ===")

        # Load OCR results if not from previous step
        if not results:
            results_file = OUTPUT_DIR / "ocr_results.json"
            if results_file.exists():
                with open(results_file) as f:
                    results = json.load(f)
            else:
                print("No OCR results. Run --ocr first.")
                return

        output_file = combine_to_text_file(results)
        print(f"\nDone! Knowledge base saved to: {output_file}")


if __name__ == "__main__":
    main()
