#!/usr/bin/env python3
import os
import urllib.request
import concurrent.futures

def download_image(url):
    try:
        filename = url.split('/')[-1].split('?')[0]
        filepath = f"images/{filename}"
        if not os.path.exists(filepath):
            urllib.request.urlretrieve(url, filepath)
        return filename
    except Exception as e:
        return f"ERROR: {url} - {e}"

os.makedirs("images", exist_ok=True)

with open("final_urls.txt") as f:
    urls = [line.strip() for line in f if line.strip()]

print(f"Stahovanie {len(urls)} obrazkov...")

with concurrent.futures.ThreadPoolExecutor(max_workers=20) as executor:
    results = list(executor.map(download_image, urls))

downloaded = len([r for r in results if not r.startswith("ERROR")])
print(f"Stiahnutych: {downloaded}/{len(urls)}")
print(f"Subory v images/: {len(os.listdir('images'))}")
