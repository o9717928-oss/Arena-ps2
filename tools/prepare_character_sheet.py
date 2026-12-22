#!/usr/bin/env python3
"""Normalize an authored transparent character sheet into individual PNG frames.

Expected input: one RGBA sheet with isolated character poses on a transparent
background. Components are detected from alpha, sorted top-to-bottom/left-to-right,
then centered into equal-size transparent cells. This is an asset-preparation
utility; it does not modify game code or assume a particular animation timing.
"""
from PIL import Image
import argparse
from pathlib import Path

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("sheet")
    ap.add_argument("--out", default="assets/generated")
    ap.add_argument("--cell-width", type=int, default=128)
    ap.add_argument("--cell-height", type=int, default=160)
    ap.add_argument("--alpha-threshold", type=int, default=12)
    args = ap.parse_args()
    im = Image.open(args.sheet).convert("RGBA")
    alpha = im.getchannel("A").point(lambda p: 255 if p >= args.alpha_threshold else 0)
    boxes = alpha.getbbox()
    if not boxes:
        raise SystemExit("Nenhum pixel visível encontrado na spritesheet.")
    # Connected-component detection through Pillow-free standard flood fill is
    # intentionally avoided; use OpenCV when available for robust isolated poses.
    try:
        import cv2
        import numpy as np
    except ImportError as exc:
        raise SystemExit("Instale opencv-python e numpy para detectar os quadros.") from exc
    mask = np.array(alpha)
    count, labels, stats, _ = cv2.connectedComponentsWithStats((mask > 0).astype("uint8"), 8)
    parts = []
    for x, y, w, h, area in stats[1:]:
        if area >= 500:
            parts.append((int(x), int(y), int(w), int(h)))
    parts.sort(key=lambda b: (b[1] // max(1, im.height // 2), b[0]))
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    for i, (x, y, w, h) in enumerate(parts, 1):
        crop = im.crop((x, y, x+w, y+h))
        crop.thumbnail((args.cell_width-8, args.cell_height-8), Image.Resampling.LANCZOS)
        cell = Image.new("RGBA", (args.cell_width, args.cell_height), (0,0,0,0))
        cell.alpha_composite(crop, ((args.cell_width-crop.width)//2, args.cell_height-crop.height))
        cell.save(out / f"frame_{i:02d}.png", optimize=True)
    print(f"{len(parts)} quadros exportados para {out}")

if __name__ == "__main__":
    main()
