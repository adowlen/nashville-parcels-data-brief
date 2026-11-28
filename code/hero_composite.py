"""Composite headline + source line onto the generated hero art over a gradient scrim (top field)."""
import glob
from PIL import Image, ImageDraw, ImageFont

ROOT = __file__.rsplit("/code/", 1)[0]
art = sorted(glob.glob(ROOT + "/hero_source/*.webp"))[0]
img = Image.open(art).convert("RGB")
W, H = img.size
# gradient scrim across the top field
scrim = Image.new("L", (1, H))
for y in range(H):
    scrim.putpixel((0, y), int(200 * max(0.0, 1 - y / (H * 0.52))))
scrim = scrim.resize((W, H))
black = Image.new("RGB", (W, H), (18, 18, 18))
img = Image.composite(black, img, scrim.point(lambda v: v // 3))
d = ImageDraw.Draw(img)
def font(sz, bold=True):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, sz)
d.text((60, 48), "MACHINE READABLE  |  NASHVILLE", font=font(30), fill=(232, 163, 61))
d.text((60, 105), "28.5% of Nashville's appraised", font=font(72), fill=(255, 255, 255))
d.text((60, 195), "parcel value is mailed to owners", font=font(72), fill=(255, 255, 255))
d.text((60, 285), "outside Davidson County", font=font(72), fill=(255, 255, 255))
d.text((60, 385), "14.1% of parcels - $71.5B of $250.7B in appraised value (derived)", font=font(34, False), fill=(180, 220, 215))
d.text((60, 440), "Source: Nashville Parcels view, Davidson County assessor roll, pulled Nov 28, 2026 (n=287,928)", font=font(26, False), fill=(170, 170, 170))
img.save(ROOT + "/hero.png")
open(ROOT + "/hero-headline.txt", "w").write("28.5% of Nashville's appraised parcel value is mailed to owners outside Davidson County\n")
print("hero saved", img.size)
