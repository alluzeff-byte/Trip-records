#!/usr/bin/env python3
"""Build images.json: a manifest of every picture folder under images/.

Used by index.html when IMAGE_SOURCE = 'r2' (option B). The page reads this
one file instead of listing folders through the GitHub API, and builds each
image URL as  R2_BASE_URL + <folder> + '/' + <file>.

Usage:
    python build_image_manifest.py

Re-run it whenever you add, remove or rename pictures, then upload the
images to R2 (see the rclone command in the README / chat notes) and deploy.

Output format:
    { "Abbotsford_25": ["IMG_20250616_111505.jpg", ...], ... }
"""

import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))
IMAGES_DIR = os.path.join(ROOT, "images")
MANIFEST_PATH = os.path.join(ROOT, "images.json")
IMAGE_EXTS = (".jpg", ".jpeg", ".png", ".gif", ".webp", ".avif")


def main():
    manifest = {}
    for folder in sorted(os.listdir(IMAGES_DIR), key=str.lower):
        path = os.path.join(IMAGES_DIR, folder)
        if not os.path.isdir(path):
            continue
        files = sorted(f for f in os.listdir(path)
                       if f.lower().endswith(IMAGE_EXTS))
        if files:
            manifest[folder] = files

    with open(MANIFEST_PATH, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=1)
        fh.write("\n")

    total = sum(len(v) for v in manifest.values())
    print(f"Wrote {MANIFEST_PATH}: {len(manifest)} folders, {total} images")


if __name__ == "__main__":
    main()
