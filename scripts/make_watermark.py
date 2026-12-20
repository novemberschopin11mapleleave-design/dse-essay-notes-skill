#!/usr/bin/env python3
"""Generate a signature watermark and bake it into the page background.

Examples:
    python scripts/make_watermark.py --name "ManYan Zhang"
    python scripts/make_watermark.py --none
"""
from __future__ import annotations
import argparse
import json
import shutil
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"
FONT = ASSETS / "fonts" / "GreatVibes-Regular.ttf"


def make_signature(name: str) -> Image.Image:
    W, H = 1800, 760
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)

    size = 250
    font = ImageFont.truetype(str(FONT), size)
    bbox = d.textbbox((0, 0), name, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    # shrink long names so they fit the signature canvas
    if tw > W * 0.84:
        size = max(90, int(size * (W * 0.84) / tw))
        font = ImageFont.truetype(str(FONT), size)
        bbox = d.textbbox((0, 0), name, font=font)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    if tw < W * 0.45:
        size = min(330, int(size * (W * 0.55) / max(tw, 1)))
        font = ImageFont.truetype(str(FONT), size)
        bbox = d.textbbox((0, 0), name, font=font)
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]

    x = (W - tw) / 2 - bbox[0]
    y = (H - th) / 2 - bbox[1] - 40
    d.text((x, y), name, font=font, fill=(247, 228, 240, 255))

    left = bbox[0] + x
    right = bbox[2] + x
    top = bbox[1] + y
    bottom = bbox[3] + y

    import math

    def bezier(pts, steps=400):
        (x0, y0), (x1, y1), (x2, y2), (x3, y3) = pts
        out = []
        for i in range(steps + 1):
            t = i / steps
            bx = (1-t)**3*x0 + 3*(1-t)**2*t*x1 + 3*(1-t)*t**2*x2 + t**3*x3
            by = (1-t)**3*y0 + 3*(1-t)**2*t*y1 + 3*(1-t)*t**2*y2 + t**3*y3
            out.append((bx, by))
        return out

    # main swash under the name
    sw1 = bezier([
        (left - 0.06 * tw, bottom + 50),
        (left + 0.22 * tw, bottom + 190),
        (left + 0.70 * tw, bottom + 5),
        (right + 0.10 * tw, bottom + 95),
    ])
    d.line(sw1, fill=(247, 228, 240, 235), width=7, joint="curve")
    # thin secondary flourish
    sw2 = bezier([
        (left + 0.10 * tw, bottom + 115),
        (left + 0.36 * tw, bottom + 260),
        (left + 0.66 * tw, bottom + 115),
        (left + 0.78 * tw, bottom + 160),
    ], steps=300)
    d.line(sw2, fill=(247, 228, 240, 150), width=3, joint="curve")

    def star(cx, cy, r, fill, inner=0.22):
        pts = []
        for k in range(8):
            ang = math.radians(45 * k)
            rr = r if k % 2 == 0 else r * inner
            pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
        d.polygon(pts, fill=fill)

    star(right - 0.02 * tw, top + 50, max(18, tw * 0.032), (247, 228, 240, 235))
    star(right + 0.02 * tw, top + 155, max(8, tw * 0.012), (247, 228, 240, 190))
    star(left - 0.02 * tw, bottom + 30, max(10, tw * 0.017), (247, 228, 240, 180))
    star(left + 0.55 * tw, bottom + 175, max(8, tw * 0.012), (247, 228, 240, 170))
    d.ellipse((right - 5, bottom - 5, right + 7, bottom + 7), fill=(247, 228, 240, 220))

    return img.rotate(-4, resample=Image.BICUBIC, expand=True)


def bake_page(sig: Image.Image) -> Image.Image:
    paper = Image.open(ASSETS / "paper.jpg").convert("RGB")
    PW, PH = paper.size
    # large faint signature over the centre
    big = sig.copy()
    big_w = int(PW * 0.78)
    big_h = int(big.height * big_w / big.width)
    big = big.resize((big_w, big_h), Image.LANCZOS)
    r, g, b, a = big.split()
    a = a.point(lambda v: int(v * 0.085))
    big.putalpha(a)
    paper.paste(big, ((PW - big_w) // 2, int(PH * 0.40)), big)
    # small but more visible signature bottom-left
    small = sig.copy()
    small_w = int(PW * 0.28)
    small_h = int(small.height * small_w / small.width)
    small = small.resize((small_w, small_h), Image.LANCZOS)
    r, g, b, a = small.split()
    a = a.point(lambda v: int(v * 0.30))
    small.putalpha(a)
    paper.paste(small, (int(PW * 0.055), int(PH * 0.855)), small)
    return paper


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", help="signature to use, e.g. 'ManYan Zhang'")
    ap.add_argument("--none", action="store_true", help="no watermark")
    args = ap.parse_args()

    if args.none:
        shutil.copy2(ASSETS / "paper.jpg", ASSETS / "paper_current.jpg")
        print("Watermark disabled: assets/paper_current.jpg = clean paper.")
        return

    name = args.name
    if not name:
        cfg = ROOT / "config.json"
        if cfg.exists():
            name = json.loads(cfg.read_text(encoding="utf-8")).get("default_watermark_name")
    if not name:
        raise SystemExit("Pass --name <signature> or --none.")

    sig = make_signature(name.strip())
    sig.save(ASSETS / "watermark_signature.png")
    paper = bake_page(sig)
    paper.save(ASSETS / "paper_current.jpg", quality=94)

    # quick preview on a dark card
    bg = Image.new("RGB", sig.size, (42, 40, 38))
    bg.paste(sig, (0, 0), sig)
    bg.save(ASSETS / "watermark_preview.jpg", quality=95)
    print(f"Watermark applied for: {name}")

if __name__ == "__main__":
    main()
