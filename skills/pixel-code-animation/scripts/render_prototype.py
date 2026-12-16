#!/usr/bin/env python3
"""Code-driven pixel animation prototype.
AI makes the sprite strip once; code owns timing, parallax, camera and render.
Logical canvas 312x176, nearest-neighbour x4 to 1248x704, 12fps, 6s.
"""
import math, os, random
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.abspath(__file__))
W, H, SCALE, FPS, DUR = 312, 176, 4, 12, 6
FRAMES = FPS * DUR
random.seed(20261213)

# ---------- sprite: split strip, chroma-key magenta, shared scale + bottom anchor ----------
def load_walk_frames(target_h=76):
    strip = Image.open(os.path.join(ROOT, "assets/walk-strip-raw.webp")).convert("RGB")
    sw, sh = strip.size
    slot = sw // 8
    frames = []
    for i in range(8):
        cell = strip.crop((i * slot, 0, (i + 1) * slot, sh)).convert("RGBA")
        px = cell.load()
        for y in range(cell.height):
            for x in range(cell.width):
                r, g, b, a = px[x, y]
                if r > 180 and g < 110 and b > 180:  # magenta key
                    px[x, y] = (r, g, b, 0)
                elif r > 150 and b > 150 and g < 140:  # fringe despill
                    px[x, y] = (int(r * .55), g, int(b * .55), 255)
        bbox = cell.getbbox()
        cell = cell.crop(bbox)
        frames.append(cell)
    # shared scale from tallest frame so size never drifts between frames
    max_h = max(f.height for f in frames)
    out = []
    for f in frames:
        nh = round(f.height * target_h / max_h)
        nw = round(f.width * target_h / max_h)
        small = f.resize((nw, nh), Image.LANCZOS)
        # re-crisp: quantize alpha
        alpha = small.getchannel("A").point(lambda a: 255 if a > 110 else 0)
        small.putalpha(alpha)
        canvas = Image.new("RGBA", (64, target_h), (0, 0, 0, 0))
        canvas.alpha_composite(small, ((64 - nw) // 2, target_h - nh))
        out.append(canvas)
    return out

WALK = load_walk_frames()

# ---------- code-drawn layered background (Morandi dusk) ----------
STARS = [(random.randrange(W), random.randrange(58), random.random() * 6.28) for _ in range(70)]
GRASS = [(random.randrange(W * 2), random.randrange(8)) for _ in range(160)]

def ridge(draw, base, amp, color, offset, seed):
    pts = []
    for x in range(-4, W + 5, 4):
        y = base + math.sin((x + offset) * .021 + seed) * amp + math.sin((x + offset) * .007 + seed * 2) * amp * .7
        pts.append((x, y))
    draw.polygon(pts + [(W + 4, H), (-4, H)], fill=color)

def pine(draw, x, y, s, color):
    draw.rectangle([x - 1, y - 4 * s, x + 1, y], fill=(62, 48, 40))
    for i, wdt in enumerate((9, 7, 5)):
        yy = y - 4 * s - i * 5 * s
        draw.polygon([(x - wdt * s // 2, yy), (x + wdt * s // 2, yy), (x, yy - 8 * s)], fill=color)

def cabin(draw, x, y):
    draw.rectangle([x, y - 22, x + 34, y], fill=(96, 74, 58))
    draw.polygon([(x - 4, y - 22), (x + 38, y - 22), (x + 17, y - 34)], fill=(70, 52, 44))
    draw.rectangle([x + 6, y - 16, x + 15, y - 7], fill=(242, 181, 68))   # lit window
    draw.rectangle([x + 22, y - 15, x + 29, y], fill=(58, 42, 34))          # door

def render(t):
    img = Image.new("RGB", (W, H), (38, 52, 78))
    d = ImageDraw.Draw(img, "RGBA")
    # banded dusk sky (hard pixel bands, no smooth gradient)
    bands = [(30,42,68),(38,52,78),(52,68,92),(76,92,110),(112,116,118),(150,128,104)]
    for i, c in enumerate(bands):
        d.rectangle([0, i * 15, W, (i + 1) * 15], fill=c)
    for x, y, ph in STARS:
        if math.sin(t * 2 + ph) > -.2:
            d.point((x, y), fill=(232, 237, 245))
    # moon + halo
    d.ellipse([252, 12, 276, 36], fill=(238, 234, 214))
    d.ellipse([246, 8, 282, 42], outline=(238, 234, 214, 60))
    scroll = t * 26  # world speed px/s at ground layer
    ridge(d, 92, 10, (74, 92, 96), scroll * .15, 1.7)     # far hills, slow parallax
    ridge(d, 112, 8, (74, 98, 76), scroll * .4, 4.1)      # mid hills
    # cabin drifts past slowly
    cabin(d, int(300 - (scroll * .4) % 420), 128)
    for i in range(7):  # mid pines
        x = int((i * 67 - scroll * .55) % (W + 60)) - 30
        pine(d, x, 132, 2, (52, 76, 62))
    ridge(d, 138, 4, (92, 104, 66), scroll, 2.3)           # ground
    d.rectangle([0, 146, W, H], fill=(104, 112, 70))
    # path the man walks on
    d.polygon([(0, 158), (W, 152), (W, 166), (0, 172)], fill=(168, 150, 112))
    for gx, gy in GRASS:  # foreground grass, fastest layer
        x = int((gx - scroll * 1.5) % (W + 8)) - 4
        d.line([(x, 168 + gy), (x + 1, 164 + gy)], fill=(70, 92, 54))
    # character: 8-frame cycle at 8fps, gentle bob, soft shadow
    fi = int(t * 8) % 8
    bob = -1 if fi in (1, 5) else 0
    cx, ground_y = 128, 164
    d.ellipse([cx - 16, ground_y - 3, cx + 18, ground_y + 3], fill=(0, 0, 0, 70))
    img_rgba = img.convert("RGBA")
    img_rgba.alpha_composite(WALK[fi], (cx - 32, ground_y - 76 + bob))
    # fireflies
    d2 = ImageDraw.Draw(img_rgba)
    for i in range(14):
        fx = (i * 47 + math.sin(t * .9 + i) * 12) % W
        fy = 118 + math.sin(t * 1.3 + i * 2.1) * 14
        if math.sin(t * 3 + i) > 0:
            d2.point((fx, fy), fill=(242, 205, 110, 255))
    return img_rgba.convert("RGB").resize((W * SCALE, H * SCALE), Image.NEAREST)

if __name__ == "__main__":
    out = os.path.join(ROOT, "output")
    os.makedirs(out, exist_ok=True)
    frames = [render(i / FPS) for i in range(FRAMES)]
    frames[0].save(os.path.join(out, "prototype.gif"), save_all=True,
                   append_images=frames[1:], duration=1000 // FPS, loop=0)
    sheet = Image.new("RGB", (W * 2, H * 2), (0, 0, 0))
    for i, idx in enumerate((0, 18, 36, 54)):
        sheet.paste(frames[idx].resize((W, H), Image.NEAREST), ((i % 2) * W, (i // 2) * H))
    sheet.save(os.path.join(out, "contact-sheet.png"))
    print("frames", FRAMES, "gif+sheet done")
