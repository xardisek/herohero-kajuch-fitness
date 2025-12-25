#!/usr/bin/env python3
"""
Collect all image URLs from HeroHero posts using Playwright.
Saves progress after each post to prevent data loss.
"""
import json
import time
from pathlib import Path
from playwright.sync_api import sync_playwright

# Paths
POSTS_FILE = Path('/Users/ksti/herohero_scraper/all_posts.json')
OUTPUT_FILE = Path('/Users/ksti/herohero_scraper/collected_urls.txt')
PROGRESS_FILE = Path('/Users/ksti/herohero_scraper/collection_progress.json')

def load_progress():
    """Load progress from previous run."""
    if PROGRESS_FILE.exists():
        with open(PROGRESS_FILE) as f:
            return json.load(f)
    return {"completed_posts": [], "total_images": 0}

def save_progress(progress):
    """Save current progress."""
    with open(PROGRESS_FILE, 'w') as f:
        json.dump(progress, f, indent=2)

def collect_images_from_post(page, post_url):
    """Navigate to post and collect all image URLs."""
    page.goto(post_url, timeout=30000)
    time.sleep(1)  # Wait for page to load

    # JavaScript to collect images and click through carousel
    collect_script = """
    async () => {
        const allImages = new Set();

        // Initial collection
        const collect = () => {
            document.querySelectorAll('img[src*="assets.herohero.co/prod/images/post"]')
                .forEach(img => allImages.add(img.src));
        };
        collect();

        // Click through carousel
        for (let i = 0; i < 30; i++) {
            const btn = [...document.querySelectorAll('button')]
                .find(b => b.innerHTML.includes('RightCaret'));
            if (!btn) break;
            btn.click();
            await new Promise(r => setTimeout(r, 200));
            collect();
        }

        return [...allImages];
    }
    """

    try:
        images = page.evaluate(collect_script)
        return images if images else []
    except Exception as e:
        print(f"  Error collecting: {e}")
        return []

def main():
    # Load posts
    with open(POSTS_FILE) as f:
        posts = json.load(f)

    print(f"Total posts to process: {len(posts)}")

    # Load previous progress
    progress = load_progress()
    completed = set(progress["completed_posts"])

    print(f"Already completed: {len(completed)} posts")
    print(f"Remaining: {len(posts) - len(completed)} posts")
    print()

    with sync_playwright() as p:
        # Launch browser (headless for speed)
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        # Process each post
        for i, post_url in enumerate(posts, 1):
            post_id = post_url.split('/')[-1]

            # Skip if already completed
            if post_id in completed:
                print(f"[{i}/{len(posts)}] Skipping (done): {post_id[:30]}...")
                continue

            print(f"[{i}/{len(posts)}] Processing: {post_id[:30]}...", end=" ")

            images = collect_images_from_post(page, post_url)

            # Save URLs to file immediately
            if images:
                with open(OUTPUT_FILE, 'a') as f:
                    for img_url in images:
                        f.write(img_url + '\n')

            # Update progress
            progress["completed_posts"].append(post_id)
            progress["total_images"] += len(images)
            save_progress(progress)

            print(f"Found {len(images)} images (Total: {progress['total_images']})")

        browser.close()

    print()
    print(f"Done! Total images collected: {progress['total_images']}")
    print(f"URLs saved to: {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
