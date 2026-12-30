#!/usr/bin/env python3
"""
Generate a subtly brand-tinted museum plaster gallery wall with an ultra-subtle,
zero-box debossed/embossed brand logo etched into the upper plaster relief.

Usage:
  python scripts/make_brand_wall.py \
    --wall assets/brand/wall_plaster_base.jpg \
    --logo assets/brand/brand_logo.png \
    --tint "#6A4B73" \
    --tint-strength 0.24 \
    --emboss-strength 0.14 \
    --out template/assets/plates/bg_gallery_wall_wide.jpg
"""
import argparse
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter


def parse_hex(hex_str: str) -> tuple[float, float, float]:
    h = hex_str.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def apply_brand_wall(
    wall_path: Path,
    logo_path: Path | None,
    out_path: Path,
    tint_hex: str = "#6A4B73",
    tint_strength: float = 0.24,
    emboss_strength: float = 0.14,
    wainscot_y_ratio: float = 0.72,
) -> None:
    wall = Image.open(wall_path).convert("RGB")
    w, h = wall.size
    arr = np.asarray(wall, dtype=np.float32)

    # 1. Soft vertical mask: tint upper plaster wall while keeping lower wood wainscoting natural
    y_grid = np.linspace(0.0, 1.0, h, dtype=np.float32)[:, None]
    plaster_mask = np.clip((wainscot_y_ratio - y_grid) / 0.08, 0.0, 1.0)
    plaster_mask = plaster_mask[:, :, None]  # (h, 1, 1)

    tr, tg, tb = parse_hex(tint_hex)
    lum = (0.299 * arr[:, :, 0] + 0.587 * arr[:, :, 1] + 0.114 * arr[:, :, 2])[:, :, None] / 255.0
    tint_rgb = np.array([tr, tg, tb], dtype=np.float32)[None, None, :] * (0.55 + 0.85 * lum)
    arr = arr * (1.0 - tint_strength * plaster_mask) + tint_rgb * (tint_strength * plaster_mask)

    # 2. Zero-padded Venetian plaster deboss/emboss relief (guarantees ZERO rectangular box artifacts!)
    if logo_path and logo_path.exists():
        logo_rgba = Image.open(logo_path).convert("RGBA")
        alpha_raw = logo_rgba.split()[-1]

        # Three tasteful placements across the wide horizontal plaster panel
        placements = [
            (0.24, 0.27, 0.21, 0.75),
            (0.55, 0.34, 0.27, 1.00),
            (0.84, 0.24, 0.18, 0.65),
        ]

        pad = 24
        for cx_ratio, cy_ratio, width_ratio, weight in placements:
            target_w = max(48, int(w * width_ratio))
            aspect = alpha_raw.height / max(1, alpha_raw.width)
            target_h = max(48, int(target_w * aspect))
            a_resized = alpha_raw.resize((target_w, target_h), Image.LANCZOS)

            # Pad alpha with zeros BEFORE blurring & shifting so edges never wrap or create a box!
            padded = Image.new("L", (target_w + 2 * pad, target_h + 2 * pad), 0)
            padded.paste(a_resized, (pad, pad))
            soft = padded.filter(ImageFilter.GaussianBlur(radius=2.2))
            a = np.asarray(soft, dtype=np.float32) / 255.0

            # Directional top-left light bevel using zero-padded slices (never np.roll!)
            ph, pw = a.shape
            shift = 3
            a_up_left = np.zeros_like(a)
            a_dn_right = np.zeros_like(a)
            a_up_left[shift:, shift:] = a[:-shift, :-shift]
            a_dn_right[:-shift, :-shift] = a[shift:, shift:]

            bevel = (a_dn_right - a_up_left)  # + highlight bottom-right, - shadow top-left
            recess = -a * 0.30                # subtle recessed plaster tone

            delta = (bevel * 34.0 + recess * 18.0) * emboss_strength * weight
            # Paste safely onto wall array
            x0 = int(w * cx_ratio) - pw // 2
            y0 = int(h * cy_ratio) - ph // 2
            x1, y1 = x0 + pw, y0 + ph

            sx0, sy0 = max(0, x0), max(0, y0)
            sx1, sy1 = min(w, x1), min(h, y1)
            if sx1 > sx0 and sy1 > sy0:
                lx0, ly0 = sx0 - x0, sy0 - y0
                lx1, ly1 = lx0 + (sx1 - sx0), ly0 + (sy1 - sy0)
                patch_delta = delta[ly0:ly1, lx0:lx1, None] * plaster_mask[sy0:sy1, :, :]
                arr[sy0:sy1, sx0:sx1, :] += patch_delta

    out_path.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).save(out_path, quality=94)
    print(f"Saved brand gallery wall: {out_path} ({w}x{h})")


def main() -> None:
    ap = argparse.ArgumentParser(description="Generate brand-tinted embossed plaster gallery wall")
    ap.add_argument("--wall", required=True, type=Path, help="Base plaster wall image (JPG/PNG)")
    ap.add_argument("--logo", type=Path, default=None, help="Transparent PNG brand logo (optional)")
    ap.add_argument("--tint", default="#6A4B73", help="Subtle brand wall tint hex color")
    ap.add_argument("--tint-strength", type=float, default=0.24, help="Tint blend strength (0.0 - 0.5)")
    ap.add_argument("--emboss-strength", type=float, default=0.14, help="Logo plaster relief strength")
    ap.add_argument("--wainscot-y", type=float, default=0.72, help="Vertical ratio where lower wood panel starts")
    ap.add_argument("--out", required=True, type=Path, help="Output JPG path")
    args = ap.parse_args()

    apply_brand_wall(
        wall_path=args.wall,
        logo_path=args.logo,
        out_path=args.out,
        tint_hex=args.tint,
        tint_strength=args.tint_strength,
        emboss_strength=args.emboss_strength,
        wainscot_y_ratio=args.wainscot_y,
    )


if __name__ == "__main__":
    main()
