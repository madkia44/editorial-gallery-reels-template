#!/usr/bin/env python3
"""
Apply a cohesive warm museum archival print grade to real photographs without
modifying or distorting faces. Supports both warm-color and silver-gelatin B&W sepia modes.

Usage:
  python scripts/grade_archival_photo.py --in raw.jpg --out graded.jpg --mode color
  python scripts/grade_archival_photo.py --in raw_bw.jpg --out graded_bw.jpg --mode sepia-bw
"""
import argparse
from pathlib import Path
import numpy as np
from PIL import Image, ImageEnhance, ImageFilter


def grade_photo(in_path: Path, out_path: Path, mode: str = "color", min_width: int = 1000) -> None:
    im = Image.open(in_path).convert("RGB")
    if im.width < min_width:
        scale = min_width / im.width
        im = im.resize((int(im.width * scale), int(im.height * scale)), Image.LANCZOS)
        im = im.filter(ImageFilter.UnsharpMask(radius=1.0, percent=70, threshold=2))

    if mode == "sepia-bw":
        im = ImageEnhance.Color(im).enhance(0.0)
        im = ImageEnhance.Contrast(im).enhance(1.08)
        arr = np.asarray(im, dtype=np.float32)
        arr[:, :, 0] = np.clip(arr[:, :, 0] * 1.05 + 6.0, 0, 255)
        arr[:, :, 1] = np.clip(arr[:, :, 1] * 0.99 + 2.0, 0, 255)
        arr[:, :, 2] = np.clip(arr[:, :, 2] * 0.86, 0, 255)
    else:
        im = ImageEnhance.Color(im).enhance(0.90)
        im = ImageEnhance.Contrast(im).enhance(1.05)
        arr = np.asarray(im, dtype=np.float32)
        arr[:, :, 0] = np.clip(arr[:, :, 0] * 1.015 + 1.5, 0, 255)
        arr[:, :, 1] = np.clip(arr[:, :, 1] * 1.002 + 0.5, 0, 255)
        arr[:, :, 2] = np.clip(arr[:, :, 2] * 0.972, 0, 255)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(arr.astype(np.uint8)).save(out_path, quality=94)
    print(f"Graded ({mode}): {out_path} ({im.size[0]}x{im.size[1]})")


def main() -> None:
    ap = argparse.ArgumentParser(description="Warm archival museum grade for real photos")
    ap.add_argument("--in", dest="inp", required=True, type=Path, help="Input image")
    ap.add_argument("--out", required=True, type=Path, help="Output image")
    ap.add_argument("--mode", choices=["color", "sepia-bw"], default="color")
    ap.add_argument("--min-width", type=int, default=1000)
    args = ap.parse_args()
    grade_photo(args.inp, args.out, args.mode, args.min_width)


if __name__ == "__main__":
    main()
