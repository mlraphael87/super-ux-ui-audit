#!/usr/bin/env python3
"""Draw numbered finding markers on screenshots.

Usage: python annotate_screens.py findings.json <screenshots_dir> <output_dir>

For every finding with a "boxes" list, each box {"screen": "S03", "x": 62, "y": 8,
"w": 20, "h": 6} (percentages of image width/height) is drawn on that screen's
image (screens[].source, looked up in <screenshots_dir>) as a rectangle coloured
by severity, labelled with the finding ID. Dropped findings are skipped.
Writes "<screen id> annotated.png" per screen. Requires Pillow.
"""
import json
import os
import sys

SEV_COLOUR = {4: (220, 38, 38), 3: (234, 88, 12), 2: (202, 138, 4), 1: (37, 99, 235), 0: (22, 163, 74)}


def load_font(size):
    from PIL import ImageFont
    for path in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
                 "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
                 "C:/Windows/Fonts/arialbd.ttf"):
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    try:
        return ImageFont.load_default(size=size)
    except TypeError:
        return ImageFont.load_default()


def main():
    if len(sys.argv) < 4:
        print(__doc__)
        sys.exit(2)
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        print("Pillow is not installed; skip annotation and describe locations in words.")
        sys.exit(0)
    data = json.load(open(sys.argv[1], encoding="utf-8"))
    src_dir, out_dir = sys.argv[2], sys.argv[3]
    os.makedirs(out_dir, exist_ok=True)
    sources = {s["id"]: s.get("source", "") for s in data.get("screens", [])}

    per_screen = {}
    for f in data.get("findings", []):
        if f.get("status") == "dropped":
            continue
        for b in f.get("boxes", []):
            per_screen.setdefault(b["screen"], []).append((f, b))

    written = 0
    for sid, items in per_screen.items():
        path = os.path.join(src_dir, sources.get(sid, ""))
        if not sources.get(sid) or not os.path.isfile(path):
            print(f"skip {sid}: image '{sources.get(sid)}' not found in {src_dir}")
            continue
        img = Image.open(path).convert("RGB")
        W, H = img.size
        draw = ImageDraw.Draw(img)
        stroke = max(3, W // 400)
        font = load_font(max(14, W // 70))
        for f, b in sorted(items, key=lambda x: x[0].get("severity", 0)):
            colour = SEV_COLOUR.get(f.get("severity", 2), (202, 138, 4))
            x0, y0 = W * b["x"] / 100, H * b["y"] / 100
            x1, y1 = x0 + W * b["w"] / 100, y0 + H * b["h"] / 100
            draw.rectangle([x0, y0, x1, y1], outline=colour, width=stroke)
            label = f["id"]
            tw, th = draw.textbbox((0, 0), label, font=font)[2:]
            pad = stroke * 2
            ly = y0 - th - 2 * pad if y0 - th - 2 * pad > 0 else y1
            draw.rectangle([x0, ly, x0 + tw + 2 * pad, ly + th + 2 * pad], fill=colour)
            draw.text((x0 + pad, ly + pad), label, fill=(255, 255, 255), font=font)
        out = os.path.join(out_dir, f"{sid} annotated.png")
        img.save(out)
        written += 1
        print(f"wrote {out} ({len(items)} markers)")
    if not written:
        print("No annotated images written (no boxes, or images not found).")


if __name__ == "__main__":
    main()
