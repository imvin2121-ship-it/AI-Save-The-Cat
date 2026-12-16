#!/usr/bin/env python3
"""V2: AI background plate + AI foreground strip, layered parallax in code.
Logical 624x352, nearest x2 to 1248x704, 12fps, 6s. Zero video quota.
"""
import math, os
from PIL import Image, ImageDraw, ImageFilter
from render_prototype import load_walk_frames

ROOT = os.path.dirname(os.path.abspath(__file__))
W, H, SCALE, FPS, DUR = 624, 352, 2, 12, 6
WALK = load_walk_frames(target_h=124)

def key_magenta(img):
    img = img.convert("RGBA")
    px = img.load()
    for y in range(img.height):
        for x in range(img.width):
            r, g, b, a = px[x, y]
            if r > 180 and g < 110 and b > 180:
                px[x, y] = (r, g, b, 0)
            elif r > 150 and b > 150 and g < 140:
                px[x, y] = (int(r * .55), g, int(b * .55), 255)
    return img

def mirror_tile(img):
    tile = Image.new("RGBA", (img.width * 2, img.height), (0, 0, 0, 0))
    tile.alpha_composite(img, (0, 0))
    tile.alpha_composite(img.transpose(Image.FLIP_LEFT_RIGHT), (img.width, 0))
    return tile

# far plate: wider than frame so it can drift slowly
far = Image.open(os.path.join(ROOT, "assets/bg-plate-far.webp")).convert("RGBA")
far = far.resize((900, 506), Image.LANCZOS).crop((0, 0, 900, H))
FAR = mirror_tile(far)
# foreground strip: keyed, scaled, bottom aligned
fg = key_magenta(Image.open(os.path.join(ROOT, "assets/fg-strip-raw.webp")))
fg = fg.resize((980, 368), Image.LANCZOS)
alpha = fg.getchannel("A").point(lambda a: 255 if a > 110 else 0).filter(ImageFilter.MinFilter(3))
fg.putalpha(alpha)
FG = mirror_tile(fg)
FG_Y = H - 300          # strip top; path sits near y=322 in frame
GROUND_Y = 330          # character feet on the path

def window(tile, offset):
    x = int(offset) % tile.width
    if x + W <= tile.width:
        return tile.crop((x, 0, x + W, tile.height))
    left = tile.crop((x, 0, tile.width, tile.height))
    right = tile.crop((0, 0, W - left.width, tile.height))
    out = Image.new("RGBA", (W, tile.height), (0, 0, 0, 0))
    out.alpha_composite(left, (0, 0)); out.alpha_composite(right, (left.width, 0))
    return out

def render(t):
    img = Image.new("RGBA", (W, H), (30, 42, 68, 255))
    img.alpha_composite(window(FAR, 170 + t * 7), (0, 0))          # far layer, slow
    img.alpha_composite(window(FG, t * 46), (0, FG_Y))       # foreground, fast
    fi = int(t * 8) % 8
    bob = -2 if fi in (1, 5) else 0
    cx = 250
    d = ImageDraw.Draw(img)
    d.ellipse([cx - 34, GROUND_Y - 5, cx + 38, GROUND_Y + 6], fill=(0, 0, 0, 80))
    # walk canvas is 64 wide in prototype units; scale up proportionally
    frame = WALK[fi].resize((107, 124), Image.NEAREST)
    img.alpha_composite(frame, (cx - 53, GROUND_Y - 124 + bob))
    for i in range(18):  # fireflies
        fx = (i * 83 + math.sin(t * .8 + i) * 16) % W
        fy = 240 + math.sin(t * 1.2 + i * 2.1) * 26
        if math.sin(t * 3 + i) > 0:
            d.ellipse([fx - 1, fy - 1, fx + 2, fy + 2], fill=(242, 205, 110, 255))
    return img.convert("RGB").resize((W * SCALE, H * SCALE), Image.NEAREST)

if __name__ == "__main__":
    out = os.path.join(ROOT, "output"); os.makedirs(out, exist_ok=True)
    frames = [render(i / FPS) for i in range(FPS * DUR)]
    frames[0].save(os.path.join(out, "prototype-v2.gif"), save_all=True,
                   append_images=frames[1:], duration=1000 // FPS, loop=0)
    sheet = Image.new("RGB", (W, H), (0, 0, 0))
    for i, idx in enumerate((0, 18, 36, 54)):
        sheet.paste(frames[idx].resize((W // 2, H // 2), Image.NEAREST),
                    ((i % 2) * W // 2, (i // 2) * H // 2))
    sheet.save(os.path.join(out, "contact-sheet-v2.png"))
    print("v2 frames", len(frames))
