#!/bin/bash
# This script will help track progress
echo "Starting batch collection..."
echo "Posts collected so far:"
if [ -f /Users/ksti/herohero_scraper/collected_data.json ]; then
    python3 -c "import json; d=json.load(open('/Users/ksti/herohero_scraper/collected_data.json')); print(f'Posts: {len(d.get(\"posts\", []))}'); print(f'Images: {sum(p.get(\"imageCount\", 0) for p in d.get(\"posts\", []))}')"
fi
