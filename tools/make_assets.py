#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, offline, deterministic).

Draws the real UI: dark premium dashboard, light-orange neon, supplier
bottleneck thermometers on the left and the five dimension gauges of the
selected supplier on the right.
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
ACCENT = (253, 186, 116)   # light orange
ACCENT2 = (251, 146, 60)
INK = (255, 247, 237)
MUTED = (254, 215, 170)

SUPPLIERS = [("Prisma Componentes", 82.7, "CRITICAL"),
             ("Terra Química", 55.4, "HIGH"),
             ("Nordal Aços", 52.1, "HIGH"),
             ("Vetor Embalagens", 48.7, "HIGH"),
             ("Lume Insumos", 14.4, "LOW"),
             ("Alba Logística", 13.9, "LOW")]
GAUGES = [("Delay", 83), ("Defects", 77), ("Cost", 72),
          ("Commun.", 100), ("Depend.", 90)]


def font(size, bold=False):
    path = ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
            else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def frame(t=0.0):
    W, H = 1200, 800
    img = Image.new("RGB", (W, H), (23, 13, 5))
    d = ImageDraw.Draw(img, "RGBA")
    for y in range(H):
        d.line([(0, y), (W, y)],
               fill=(23 + int(14 * y / H), 13 + int(7 * y / H), 5))
    d.ellipse([-200, -240, 420, 320], fill=(249, 115, 22, 60))
    d.ellipse([840, 460, 1380, 980], fill=(124, 45, 18, 70))
    progress = min(1.0, 0.25 + t * 0.95)
    # top bar
    d.rounded_rectangle([48, 32, 520, 88], 28, fill=(255, 255, 255, 18),
                        outline=(255, 255, 255, 45))
    d.text((72, 46), "ARA 1246 · Supplier Consultant",
           font=font(24, True), fill=INK)
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = 930 + i * 72
        d.rounded_rectangle([x, 32, x + 60, 88], 28,
                            fill=ACCENT if i == 0 else (255, 255, 255, 20))
        d.text((x + 16, 48), lab, font=font(20, True),
               fill=(67, 20, 7) if i == 0 else MUTED)
    d.text((52, 108), "Bottleneck thermometers", font=font(34, True), fill=INK)
    # KPI cards
    kpis = [("SUPPLIERS", "6"), ("AVERAGE RISK", "44.5"),
            ("CRITICAL", "1"), ("HOTTEST", "82.7")]
    for i, (lab, val) in enumerate(kpis):
        x = 48 + i * 282
        d.rounded_rectangle([x, 162, x + 262, 252], 24,
                            fill=(255, 255, 255, 16),
                            outline=(255, 255, 255, 45))
        d.text((x + 22, 178), lab, font=font(17, True), fill=ACCENT)
        d.text((x + 22, 202), val, font=font(36, True), fill=INK)
    # left: thermometer list
    d.rounded_rectangle([48, 276, 620, 756], 30, fill=(255, 255, 255, 14),
                        outline=(255, 255, 255, 45), width=2)
    for i, (name, risk, sev) in enumerate(SUPPLIERS):
        y = 300 + i * 76
        if i == 0:
            d.rounded_rectangle([68, y - 8, 600, y + 62], 18,
                                outline=ACCENT + (255,), width=2)
        d.text((84, y), name, font=font(20, True), fill=INK)
        d.text((470, y), f"{sev} {risk:.1f}", font=font(17, True), fill=ACCENT)
        # zone tube
        x0, x1, ty = 84, 560, y + 32
        zones = [(0, 25, (63, 98, 18)), (25, 45, (161, 98, 7)),
                 (45, 65, (194, 65, 12)), (65, 100, (153, 27, 27))]
        for low, high, col in zones:
            zx = x0 + (x1 - x0) * low / 100
            zw = (x1 - x0) * (high - low) / 100
            d.rounded_rectangle([zx, ty, zx + zw, ty + 16], 8, fill=col + (200,))
        fill_w = (x1 - x0) * risk / 100 * progress
        d.rounded_rectangle([x0, ty, x0 + fill_w, ty + 16],
                            max(1, min(7, int((fill_w - 2) // 2))), fill=ACCENT2)
        bx = x0 + fill_w
        d.ellipse([bx - 13, ty - 5, bx + 13, ty + 21], fill=ACCENT,
                  outline=INK, width=2)
    # right: diagnosis gauges
    d.rounded_rectangle([644, 276, 1152, 756], 30, fill=(255, 255, 255, 14),
                        outline=(255, 255, 255, 45), width=2)
    d.text((676, 300), "Prisma Componentes", font=font(23, True), fill=INK)
    d.rounded_rectangle([972, 296, 1120, 334], 19, fill=(127, 29, 29))
    d.text((992, 304), "CRITICAL", font=font(17, True), fill=(254, 202, 202))
    for i, (lab, val) in enumerate(GAUGES):
        cx = 716 + i * 94
        d.text((cx - 20, 352), str(val), font=font(24, True), fill=INK)
        top, bot = 392, 572
        zones = [(0, 25, (63, 98, 18)), (25, 45, (161, 98, 7)),
                 (45, 65, (194, 65, 12)), (65, 100, (153, 27, 27))]
        for low, high, col in zones:
            zy1 = bot - (bot - top) * high / 100
            zy2 = bot - (bot - top) * low / 100
            d.rounded_rectangle([cx - 15, zy1, cx + 15, zy2], 8,
                                fill=col + (190,))
        fh = (bot - top) * val / 100 * progress
        d.rounded_rectangle([cx - 10, bot - fh, cx + 10, bot], 8, fill=ACCENT)
        d.text((cx - 34, 584), lab, font=font(16, True), fill=MUTED)
    d.rounded_rectangle([676, 628, 1120, 724], 18, fill=(251, 146, 60, 36),
                        outline=ACCENT + (160,), width=2)
    d.text((696, 644), "Probable cause: delays + slow answers", font=font(19, True), fill=INK)
    d.text((696, 676), "P1 delivery SLA · P1 corrective plan (8D)", font=font(18), fill=MUTED)
    d.text((696, 700), "P1 qualify a second source", font=font(18), fill=MUTED)
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(0.85).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(i / 11) for i in range(12)]
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                   append_images=frames[1:], duration=140, loop=0)
    print("assets ok")


if __name__ == "__main__":
    main()
