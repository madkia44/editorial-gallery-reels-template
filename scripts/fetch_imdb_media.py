#!/usr/bin/env python3
"""
Download official high-resolution movie posters (tt...) or verified real-person
portraits (nm...) via IMDb's public suggestion JSON API.

Usage:
  python scripts/fetch_imdb_media.py --id tt0105695 --out template/assets/posters/poster_unforgiven.jpg
  python scripts/fetch_imdb_media.py --query "Kyle Eastwood" --out assets/plates/kyle_raw.jpg
"""
import argparse
import json
import urllib.parse
import urllib.request
from pathlib import Path
from PIL import Image

HEADERS = {"User-Agent": "EditorialGalleryReels/1.0"}


def fetch_media(query_or_id: str, out_path: Path, width: int = 1000) -> None:
    slug = urllib.parse.quote(query_or_id.strip())
    url = f"https://v3.sg.media-imdb.com/suggestion/x/{slug}.json"
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    items = data.get("d", [])
    if not items:
        raise SystemExit(f"No IMDb results found for: {query_or_id}")

    chosen = None
    for item in items:
        if item.get("id", "").lower() == query_or_id.strip().lower() and item.get("i", {}).get("imageUrl"):
            chosen = item
            break
    if chosen is None:
        for item in items:
            if item.get("i", {}).get("imageUrl"):
                chosen = item
                break

    if not chosen:
        raise SystemExit(f"No image URL returned for: {query_or_id}")

    raw_url = chosen["i"]["imageUrl"]
    hi_url = raw_url.replace("._V1_.", f"._V1_UX{width}_.")
    out_path.parent.mkdir(parents=True, exist_ok=True)

    try:
        img_req = urllib.request.Request(hi_url, headers=HEADERS)
        out_path.write_bytes(urllib.request.urlopen(img_req, timeout=25).read())
    except Exception:
        img_req = urllib.request.Request(raw_url, headers=HEADERS)
        out_path.write_bytes(urllib.request.urlopen(img_req, timeout=25).read())

    im = Image.open(out_path)
    print(f"Downloaded [{chosen.get('id')}] {chosen.get('l')} -> {out_path} ({im.size[0]}x{im.size[1]})")


def main() -> None:
    ap = argparse.ArgumentParser(description="Fetch verified posters/portraits via IMDb suggestion API")
    group = ap.add_mutually_exclusive_group(required=True)
    group.add_argument("--id", help="Exact IMDb ID (e.g. tt0105695 or nm0247762)")
    group.add_argument("--query", help="Search query (movie title or person name)")
    ap.add_argument("--out", required=True, type=Path, help="Output image path")
    ap.add_argument("--width", type=int, default=1000, help="Requested image width (default: 1000)")
    args = ap.parse_args()
    fetch_media(args.id or args.query, args.out, args.width)


if __name__ == "__main__":
    main()
