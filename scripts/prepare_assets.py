"""Optimiza los recursos originales y construye la portada Open Graph (1200x630)."""
from __future__ import annotations

import math
import os
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent.parent
IMG = ROOT / "assets" / "img"
OG_DIR = ROOT / "assets" / "og"
FONTS = Path(r"C:\Users\Evian\AppData\Local\Temp\opencode\fonts")

NAVY = (10, 30, 58)
DEEP = (16, 44, 80)
CLINICAL = (23, 105, 170)
CHAMPAGNE = (214, 192, 150)
WHITE = (255, 255, 255)


WEIGHTS = {
    "Light": 300, "Regular": 400, "Medium": 500,
    "SemiBold": 600, "Bold": 700,
}


def font(path: Path, size: int, weight: str | None = None, opsz: int | None = None):
    f = ImageFont.truetype(str(path), size)
    axes = {}
    if weight:
        axes["Weight"] = WEIGHTS[weight]
    if opsz is not None:
        axes["Optical size"] = opsz
    if axes:
        f.set_variation_by_axes([
            axes.get(a["name"].decode(), a["default"]) for a in f.get_variation_axes()
        ])
    return f


def vertical_gradient(size, top, bottom):
    w, h = size
    strip = Image.new("RGB", (1, h))
    px = strip.load()
    for y in range(h):
        t = y / max(h - 1, 1)
        px[0, y] = tuple(round(a + (b - a) * t) for a, b in zip(top, bottom))
    return strip.resize((w, h))


def build_og():
    OG_DIR.mkdir(parents=True, exist_ok=True)
    S = 2
    W, H = 1200 * S, 630 * S

    # Base diagonal deep-blue field
    base = vertical_gradient((W, H), NAVY, DEEP)
    px = base.load()
    for y in range(H):
        for x in range(W):
            # horizontal transition toward clinical blue on the right + soft radial glow
            t = max(0.0, min(1.0, (x / W) * 0.85 + (1 - y / H) * 0.15))
            glow = math.exp(-(((x - 0.82 * W) / (0.42 * W)) ** 2 + ((y - 0.48 * H) / (0.55 * H)) ** 2))
            r, g, b = px[x, y]
            px[x, y] = (
                max(0, min(255, int(r + (CLINICAL[0] - r) * t * 0.72 + glow * 8))),
                max(0, min(255, int(g + (CLINICAL[1] - g) * t * 0.72 + glow * 24))),
                max(0, min(255, int(b + (CLINICAL[2] - b) * t * 0.72 + glow * 42))),
            )

    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)

    # Biomechanical concentric alignment arcs on the right
    cx, cy = int(0.84 * W), int(0.50 * H)
    for i, radius in enumerate(range(90 * S, 700 * S, 62 * S)):
        alpha = max(12, 78 - i * 6)
        d.ellipse((cx - radius, cy - radius, cx + radius, cy + radius),
                  outline=(*CHAMPAGNE, alpha), width=1 * S if i % 2 else 2 * S)
    for radius in (150 * S, 275 * S, 400 * S):
        d.arc((cx - radius, cy - radius, cx + radius, cy + radius),
              start=195, end=345, fill=(*WHITE, 48), width=2 * S)

    # Vertical alignment axis + fine technical ticks
    d.line((cx, 40 * S, cx, H - 40 * S), fill=(*CHAMPAGNE, 55), width=1 * S)
    for y in range(70 * S, H - 60 * S, 28 * S):
        length = 12 * S if (y // (28 * S)) % 4 == 0 else 6 * S
        d.line((cx - length, y, cx + length, y), fill=(*CHAMPAGNE, 60), width=1 * S)

    # Subtle vertical rhythm lines across the right field
    for x in range(int(0.58 * W), W, 46 * S):
        d.line((x, 0, x, H), fill=(*WHITE, 10), width=1 * S)

    # Architectural inner frame
    m = 28 * S
    d.rectangle((m, m, W - m, H - m), outline=(*CHAMPAGNE, 95), width=1 * S)
    # Corner accents
    c = 34 * S
    for (x0, y0, sx, sy) in ((m, m, 1, 1), (W - m, m, -1, 1), (m, H - m, 1, -1), (W - m, H - m, -1, -1)):
        d.line((x0, y0, x0 + sx * c, y0), fill=(*CHAMPAGNE, 175), width=2 * S)
        d.line((x0, y0, x0, y0 + sy * c), fill=(*CHAMPAGNE, 175), width=2 * S)

    # Dark gradient veil on the left for impeccable typographic contrast
    veil = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    vd = ImageDraw.Draw(veil)
    for x in range(int(0.72 * W)):
        alpha = int(150 * (1 - x / (0.72 * W)) ** 1.35)
        vd.line((x, 0, x, H), fill=(*NAVY, alpha))
    overlay = Image.alpha_composite(veil, overlay)

    canvas = Image.alpha_composite(base.convert("RGBA"), overlay)

    # Original brand logo in a refined white plate at top-left
    lx, ly = 68 * S, 62 * S
    plate = Image.new("RGBA", (116 * S, 92 * S), (255, 255, 255, 245))
    pd = ImageDraw.Draw(plate)
    pd.rectangle((0, 0, 116 * S - 1, 92 * S - 1), outline=(*CHAMPAGNE, 210), width=1 * S)
    logo = Image.open(IMG / "logo-header.png").convert("RGBA")
    logo.thumbnail((88 * S, 70 * S), Image.Resampling.LANCZOS)
    plate.alpha_composite(logo, ((116 * S - logo.width) // 2, (92 * S - logo.height) // 2))
    canvas.alpha_composite(plate, (lx, ly))

    text = ImageDraw.Draw(canvas)
    x = 68 * S
    y = 196 * S

    # Eyebrow
    text.line((x, y, x + 58 * S, y), fill=(*CHAMPAGNE, 230), width=2 * S)
    text.text((x + 72 * S, y - 12 * S), "ODONTOKINÉTICA  ·  CIUDAD DE MÉXICO",
              font=font(FONTS / "dmsans.ttf", 16 * S, "SemiBold"), fill=(214, 232, 250, 235))
    y += 40 * S

    # Main serif title
    title_font = font(FONTS / "cormorant.ttf", 92 * S, "SemiBold")
    text.text((x, y - 10 * S), "Odontokinética", font=title_font, fill=(255, 255, 255, 255))
    y += 106 * S

    # Doctor name
    text.text((x, y), "Dra. Yazmín Vivian Carlos",
              font=font(FONTS / "dmsans.ttf", 29 * S, "Medium", 32), fill=(220, 238, 255, 255))
    y += 54 * S

    # Description
    text.text((x, y), "Especialistas en Orthokinética, ortodoncia",
              font=font(FONTS / "dmsans.ttf", 21 * S, "Regular", 18), fill=(196, 219, 240, 235))
    text.text((x, y + 32 * S), "y equilibrio postural",
              font=font(FONTS / "dmsans.ttf", 21 * S, "Regular", 18), fill=(196, 219, 240, 235))

    # Bottom signature line
    by = 552 * S
    text.line((x, by - 26 * S, x + 500 * S, by - 26 * S), fill=(*CHAMPAGNE, 100), width=1 * S)
    text.text((x, by), "Consulta privada desde 1982  ·  Salud articular y equilibrio corporal",
              font=font(FONTS / "dmsans.ttf", 14 * S, "Medium", 14), fill=(214, 192, 150, 220))

    final = canvas.convert("RGB").resize((1200, 630), Image.Resampling.LANCZOS)
    out = OG_DIR / "odontokinetica-og.jpg"
    final.save(out, "JPEG", quality=92, optimize=True, progressive=True, subsampling=0)
    print("OG:", out, final.size, out.stat().st_size, "bytes")


def optimize_originals():
    duplicate = IMG / "header-inicio-01.png"
    if duplicate.exists():
        duplicate.unlink()
    total_before = total_after = 0
    for path in sorted(IMG.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in {".jpg", ".png"}:
            continue
        total_before += path.stat().st_size
        with Image.open(path) as im:
            if path.suffix.lower() == ".jpg":
                im = im.convert("RGB")
                im.save(path, "JPEG", quality=84, optimize=True, progressive=True)
            else:
                im.save(path, "PNG", optimize=True)
        total_after += path.stat().st_size
    print(f"Originales optimizados: {total_before:,} -> {total_after:,} bytes")


if __name__ == "__main__":
    optimize_originals()
    build_og()
