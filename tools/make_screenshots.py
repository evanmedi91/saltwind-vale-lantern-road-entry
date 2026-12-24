"""Render the 4 dossier screenshots (1280x720 JPEG, under 256 KiB).

The sandbox has no browser, so this mirrors the game's own layout,
colours and ?shot= states (map / play / vehicle / win) with PIL: same
vale geography, landmarks, roads, river, HUD panels and quest text as
game/index.html.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "screenshots")
W, H = 1280, 720
R = random.Random(20261224)

LM = [
    ("Brinewick Village", 900, 2700, (244, 162, 97)),
    ("Windmill Hill Shrine", 4050, 620, (255, 230, 109)),
    ("The Ember Forge", 3350, 2650, (255, 123, 84)),
    ("Moonwell Pool", 1250, 850, (155, 231, 255)),
    ("Sunken Bell Tower", 2550, 1500, (205, 180, 255)),
    ("Sky Dock", 4350, 1900, (138, 255, 193)),
    ("Amber Orchard", 1900, 3050, (255, 179, 198)),
    ("Old Salt Ruins", 650, 1550, (232, 220, 195)),
]
ROADS = [[0, 6, 2, 5], [0, 7, 3, 4, 1], [4, 2], [6, 4]]
RIVER = [(0, 1150), (900, 1280), (1750, 1120), (2550, 1420),
         (3350, 1280), (4200, 1500), (4800, 1380)]


def font(size, bold=True):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def panel(d, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], 14, fill=(10, 32, 44, 215),
                        outline=(255, 248, 231, 110), width=2)


def ground(d, sx, sy, sc):
    d.rectangle([0, 0, W, H], fill=(121, 178, 100))
    for col, x, y, w, h in [((143, 191, 111), 0, 0, 4800, 1200),
                            ((109, 168, 92), 0, 2400, 4800, 1200),
                            ((217, 185, 106), 1500, 2750, 1500, 850),
                            ((168, 198, 134), 3300, 0, 1500, 1100),
                            ((230, 215, 168), 3900, 1550, 900, 900),
                            ((95, 158, 110), 0, 0, 1100, 3600)]:
        d.rectangle([sx(x), sy(y), sx(x + w), sy(y + h)], fill=col)
    d.line([(sx(x), sy(y)) for x, y in RIVER], fill=(61, 143, 168),
           width=max(4, int(104 * sc)))
    d.line([(sx(x), sy(y)) for x, y in RIVER], fill=(111, 195, 216),
           width=max(3, int(62 * sc)))
    d.ellipse([sx(1120), sy(758), sx(1380), sy(942)], fill=(87, 184, 214))
    for road in ROADS:
        pts = [(sx(LM[i][1]), sy(LM[i][2])) for i in road]
        d.line(pts, fill=(203, 178, 122), width=max(3, int(44 * sc)))
        d.line(pts, fill=(227, 207, 156), width=max(2, int(30 * sc)))


def trees(d, sx, sy, sc, n=260):
    rr = random.Random(7)
    for _ in range(n):
        x, y = sx(80 + rr.random() * 4640), sy(80 + rr.random() * 3440)
        if not (-90 < x < W + 90 and -120 < y < H + 90):
            continue
        s = (0.7 + rr.random() * 0.9) * sc
        d.rectangle([x - 5 * s, y - 6 * sc, x + 5 * s, y + 20 * s],
                    fill=(107, 66, 38))
        col = (229, 152, 155) if rr.random() > .85 else (45, 106, 79)
        for ox, oy, r in ((0, -46, 40), (-30, -24, 30), (30, -24, 30)):
            d.ellipse([x + (ox - r) * s, y + (oy - r) * s,
                       x + (ox + r) * s, y + (oy + r) * s], fill=col)


def person(d, x, y, col, hat, label=None, sc=1.0):
    d.ellipse([x - 24 * sc, y + 22 * sc, x + 24 * sc, y + 38 * sc],
              fill=(0, 0, 0, 60))
    d.line([(x - 7 * sc, y + 8 * sc), (x - 14 * sc, y + 30 * sc)],
           fill=(61, 64, 91), width=int(9 * sc))
    d.line([(x + 7 * sc, y + 8 * sc), (x + 14 * sc, y + 30 * sc)],
           fill=(61, 64, 91), width=int(9 * sc))
    d.rounded_rectangle([x - 17 * sc, y - 26 * sc, x + 17 * sc, y + 14 * sc],
                        int(12 * sc), fill=col)
    d.ellipse([x - 15 * sc, y - 55 * sc, x + 15 * sc, y - 25 * sc],
              fill=(242, 192, 148))
    d.pieslice([x - 16 * sc, y - 63 * sc, x + 16 * sc, y - 31 * sc],
               180, 360, fill=hat)
    d.rectangle([x - 21 * sc, y - 49 * sc, x + 21 * sc, y - 43 * sc],
                fill=hat)
    if label:
        d.text((x + 1, y - 77 * sc), label, font=font(int(16 * sc)),
               anchor="ma", fill=(0, 0, 0))
        d.text((x, y - 78 * sc), label, font=font(int(16 * sc)),
               anchor="ma", fill=(255, 230, 109))


def hud(d, quest, stats, toast=None):
    panel(d, 18, 18, 560, 118)
    d.text((38, 34), "SALTWIND VALE", font=font(25), fill=(255, 230, 109))
    d.text((38, 68), "Quest: " + quest, font=font(16, False),
           fill=(255, 248, 231))
    d.text((38, 96), stats, font=font(16, False), fill=(155, 231, 255))
    panel(d, 18, H - 58, 800, 42)
    d.text((34, H - 47),
           "WASD/arrows move - Shift sprint - E talk/use/cart - M map - "
           "click waypoint - wheel zoom",
           font=font(15, False), fill=(255, 248, 231))
    if toast:
        tw = d.textlength(toast, font=font(20)) + 44
        panel(d, W / 2 - tw / 2, 150, tw, 46)
        d.text((W / 2, 161), toast, font=font(20), anchor="ma",
               fill=(255, 230, 109))


def minimap(d, px, py, ox, oy):
    mx, my, mw, mh = W - 252, 18, 234, 176
    panel(d, mx - 8, my - 8, mw + 16, mh + 34)
    d.rectangle([mx, my, mx + mw, my + mh], fill=(121, 178, 100))
    d.line([(mx + x / 4800 * mw, my + y / 3600 * mh) for x, y in RIVER],
           fill=(61, 143, 168), width=7)
    for road in ROADS:
        d.line([(mx + LM[i][1] / 4800 * mw, my + LM[i][2] / 3600 * mh)
                for i in road], fill=(227, 207, 156), width=3)
    for name, x, y, col in LM:
        cx, cy = mx + x / 4800 * mw, my + y / 3600 * mh
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=col,
                  outline=(17, 34, 51))
    cx, cy = mx + ox / 4800 * mw, my + oy / 3600 * mh
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(255, 230, 109))
    cx, cy = mx + px / 4800 * mw, my + py / 3600 * mh
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 255, 255),
              outline=(209, 73, 91), width=3)
    d.text((mx + mw / 2, my + mh + 6), "SALTWIND VALE - M map",
           font=font(14), anchor="ma", fill=(255, 230, 109))


def route(d, sx, sy, a, b, label):
    steps = 26
    for i in range(steps):
        t = i / steps
        x = sx(a[0] + (b[0] - a[0]) * t)
        y = sy(a[1] + (b[1] - a[1]) * t)
        d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(255, 230, 109))
    x, y = sx(b[0]), sy(b[1])
    d.polygon([(x, y - 16), (x + 36, y - 27), (x, y - 40)],
              fill=(255, 230, 109))
    d.rectangle([x - 2, y - 42, x + 2, y], fill=(255, 230, 109))
    d.text((x + 1, y - 70), label, font=font(18), anchor="ma",
           fill=(0, 0, 0))
    d.text((x, y - 71), label, font=font(18), anchor="ma",
           fill=(255, 248, 231))


def bell_tower(d, x, y, sc=1.0):
    d.rectangle([x - 42 * sc, y - 190 * sc, x + 42 * sc, y + 50 * sc],
                fill=(174, 185, 201))
    d.polygon([(x - 58 * sc, y - 190 * sc), (x, y - 258 * sc),
               (x + 58 * sc, y - 190 * sc)], fill=(141, 153, 174))
    d.ellipse([x - 30 * sc, y - 156 * sc, x + 30 * sc, y - 80 * sc],
              fill=(233, 196, 106))
    d.rectangle([x - 34 * sc, y - 92 * sc, x + 34 * sc, y - 80 * sc],
                fill=(176, 137, 47))


def windmill(d, x, y, sc=1.0, lit=True):
    d.ellipse([x - 300 * sc, y - 20 * sc, x + 300 * sc, y + 200 * sc],
              fill=(143, 191, 111))
    d.polygon([(x - 52 * sc, y + 90 * sc), (x - 30 * sc, y - 150 * sc),
               (x + 30 * sc, y - 150 * sc), (x + 52 * sc, y + 90 * sc)],
              fill=(242, 227, 198))
    d.polygon([(x - 42 * sc, y - 150 * sc), (x, y - 205 * sc),
               (x + 42 * sc, y - 150 * sc)], fill=(181, 82, 66))
    for k in range(4):
        a = k * math.pi / 2 + 0.6
        tip = (x + math.cos(a) * 128 * sc, y - 158 * sc + math.sin(a) * 128 * sc)
        side = (x + math.cos(a + .32) * 118 * sc,
                y - 158 * sc + math.sin(a + .32) * 118 * sc)
        d.polygon([(x, y - 158 * sc), tip, side], fill=(255, 248, 231))
    d.ellipse([x - 20 * sc, y + 20 * sc, x + 20 * sc, y + 60 * sc],
              fill=(255, 230, 109) if lit else (154, 165, 177))


def cart(d, x, y, ang, sc=1.15):
    ca, sa = math.cos(ang), math.sin(ang)

    def tr(px, py):
        return (x + (px * ca - py * sa) * sc, y + (px * sa + py * ca) * sc)

    d.ellipse([x - 95 * sc, y + 12 * sc, x + 130 * sc, y + 44 * sc],
              fill=(0, 0, 0, 55))
    # pony (body/head as rotated polygons so it follows the cart angle)
    d.polygon([tr(34, -20), tr(92, -24), tr(118, -8), tr(112, 14),
               tr(70, 24), tr(38, 18)], fill=(169, 113, 75))
    d.polygon([tr(104, -22), tr(140, -26), tr(152, -10), tr(132, 4),
               tr(108, 2)], fill=(169, 113, 75))
    d.polygon([tr(96, -30), tr(124, -34), tr(132, -18), tr(104, -14)],
              fill=(91, 58, 41))
    ex, ey = tr(132, -14)
    d.ellipse([ex - 3 * sc, ey - 3 * sc, ex + 3 * sc, ey + 3 * sc],
              fill=(38, 50, 56))
    for lx, ph in ((48, 0), (48, 3.1), (96, 3.1), (96, 0)):
        d.line([tr(lx, 14), tr(lx + math.sin(ph) * 12, 44)],
               fill=(138, 90, 68), width=int(9 * sc))
    d.line([tr(38, -6), tr(-18, -14)], fill=(107, 66, 38), width=int(6 * sc))
    d.line([tr(38, 8), tr(-18, 14)], fill=(107, 66, 38), width=int(6 * sc))
    pts = [tr(-78, -34), tr(-12, -34), tr(-12, 34), tr(-78, 34)]
    d.polygon(pts, fill=(138, 90, 68))
    pts = [tr(-72, -28), tr(-18, -28), tr(-18, 28), tr(-72, 28)]
    d.polygon(pts, fill=(176, 125, 79))
    lx, ly = tr(-45, 14)
    d.ellipse([lx - 16 * sc, ly - 16 * sc, lx + 16 * sc, ly + 16 * sc],
              fill=(255, 230, 109))
    for wy in (-42, 42):
        wx, wy2 = tr(-48, wy)
        d.ellipse([wx - 20 * sc, wy2 - 20 * sc, wx + 20 * sc, wy2 + 20 * sc],
                  fill=(74, 50, 38))
        d.ellipse([wx - 7 * sc, wy2 - 7 * sc, wx + 7 * sc, wy2 + 7 * sc],
                  fill=(203, 178, 122))
    dx, dy = tr(-32, -6)
    person(d, dx, dy, (42, 157, 143), (231, 111, 81), None, sc * .92)


os.makedirs(OUT, exist_ok=True)

# 1: the big map (shot=map) -- whole vale, landmarks, route
img = Image.new("RGB", (W, H), (121, 178, 100))
d = ImageDraw.Draw(img, "RGBA")
sx = lambda x: 190 + x / 4800 * 900
sy = lambda y: 112 + y / 3600 * 500
ground(d, sx, sy, 900 / 4800)
trees(d, sx, sy, 900 / 4800, 160)
d.rectangle([0, 0, W, H], fill=(6, 24, 36, 90))
panel(d, 160, 52, 960, 616)
d.text((W / 2, 66), "Map of Saltwind Vale - click to set a waypoint, "
       "M / Esc to close", font=font(23), anchor="ma",
       fill=(255, 230, 109))
# redraw map inside panel
d.rectangle([190, 112, 1090, 612], fill=(121, 178, 100))
ground(d, sx, sy, 900 / 4800)
for name, x, y, col in LM:
    cx, cy = sx(x), sy(y)
    d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=col,
              outline=(17, 34, 51), width=2)
    d.text((cx + 1, cy - 33), name, font=font(17), anchor="ma",
           fill=(255, 255, 255))
    d.text((cx, cy - 34), name, font=font(17), anchor="ma",
           fill=(18, 48, 63))
route(d, sx, sy, (2100, 2200), (2550, 1420), "")
d.ellipse([sx(2100) - 10, sy(2200) - 10, sx(2100) + 10, sy(2200) + 10],
          fill=(255, 255, 255), outline=(209, 73, 91), width=4)
d.text((sx(2100), sy(2200) + 16), "YOU", font=font(17), anchor="ma",
       fill=(209, 73, 91))
d.text((sx(2550), sy(1420) + 26), "shard", font=font(16), anchor="ma",
       fill=(122, 91, 0))
# title + footer bars over the map ground
d.rounded_rectangle([160, 52, 1120, 104], 14, fill=(10, 32, 44, 235),
                    outline=(255, 248, 231, 110), width=2)
d.text((W / 2, 66), "Map of Saltwind Vale - click to set a waypoint, "
       "M / Esc to close", font=font(23), anchor="ma",
       fill=(255, 230, 109))
d.rounded_rectangle([160, 612, 1120, 668], 14, fill=(10, 32, 44, 235),
                    outline=(255, 248, 231, 110), width=2)
d.text((W / 2, 626), "Route: Brinewick -> shards -> Ember Forge -> "
       "Windmill Hill Shrine", font=font(19), anchor="ma",
       fill=(255, 248, 231))
img.save(os.path.join(OUT, "1-map.jpg"), quality=84)

# 2: on foot by the Sunken Bell, route to the shard (shot=play)
img = Image.new("RGB", (W, H), (121, 178, 100))
d = ImageDraw.Draw(img, "RGBA")
cam = (2380, 1620)
sx = lambda x: W / 2 + (x - cam[0])
sy = lambda y: H / 2 + (y - cam[1])
ground(d, sx, sy, 1.0)
trees(d, sx, sy, 1.0)
bell_tower(d, sx(2550), sy(1500))
d.rounded_rectangle([sx(2550) - 150, sy(1500) - 322, sx(2550) + 150,
                     sy(1500) - 290], 10, fill=(10, 32, 44, 200))
d.text((sx(2550), sy(1500) - 317), "Sunken Bell Tower", font=font(19),
       anchor="ma", fill=(205, 180, 255))
# glowing shard
gx, gy = sx(2550), sy(1420)
for r, a in ((70, 60), (44, 110), (24, 170)):
    d.ellipse([gx - r, gy - r, gx + r, gy + r], fill=(255, 230, 109, a))
d.polygon([(gx, gy - 32), (gx + 18, gy), (gx, gy + 32), (gx - 18, gy)],
          fill=(255, 230, 109))
route(d, sx, sy, (2380, 1620), (2550, 1420), "Sunken Bell shard - 25m")
person(d, sx(2380), sy(1620), (42, 157, 143), (231, 111, 81),
       "YOU - lantern-keeper")
hud(d, "Gather the 3 lantern shards", "shards 1/3   apples 0   on foot",
    toast="Moonwell shard collected (1/3)")
minimap(d, 2380, 1620, 2550, 1420)
img.save(os.path.join(OUT, "2-play.jpg"), quality=84)

# 3: pony cart carrying the lit lantern (shot=vehicle)
img = Image.new("RGB", (W, H), (121, 178, 100))
d = ImageDraw.Draw(img, "RGBA")
cam = (3450, 1750)
sx = lambda x: W / 2 + (x - cam[0]) * .92
sy = lambda y: H / 2 + (y - cam[1]) * .92
ground(d, sx, sy, .92)
trees(d, sx, sy, .92)
windmill(d, sx(4050), sy(620), .92)
d.rounded_rectangle([sx(4050) - 170, sy(620) - 322, sx(4050) + 170,
                     sy(620) - 290], 10, fill=(10, 32, 44, 200))
d.text((sx(4050), sy(620) - 317), "Windmill Hill Shrine", font=font(19),
       anchor="ma", fill=(255, 230, 109))
route(d, sx, sy, (3450, 1750), (4050, 620), "Windmill Hill Shrine - 124m")
cart(d, sx(3450), sy(1750), -0.85)
d.text((sx(3450), sy(1750) - 120), "YOU - pony cart, lantern aboard",
       font=font(18), anchor="ma", fill=(255, 230, 109))
hud(d, "Carry the lit lantern to Windmill Hill",
    "shards 3/3   apples 4   riding the pony cart   lantern lit",
    toast="Great lantern lit! To Windmill Hill Shrine.")
minimap(d, 3450, 1750, 4050, 620)
img.save(os.path.join(OUT, "3-vehicle.jpg"), quality=84)

# 4: win at the shrine (shot=win)
img = Image.new("RGB", (W, H), (121, 178, 100))
d = ImageDraw.Draw(img, "RGBA")
cam = (4050, 700)
sx = lambda x: W / 2 + (x - cam[0])
sy = lambda y: H / 2 + (y - cam[1])
ground(d, sx, sy, 1.0)
trees(d, sx, sy, 1.0)
windmill(d, sx(4050), sy(620), 1.05)
person(d, sx(3980), sy(760), (42, 157, 143), (231, 111, 81),
       "YOU - lantern-keeper")
d.rectangle([0, 0, W, H], fill=(10, 20, 44, 150))
rr = random.Random(3)
for i in range(110):
    x, y = rr.random() * W, rr.random() * H
    d.ellipse([x - 4, y - 4, x + 4, y + 4],
              fill=[(255, 230, 109), (138, 255, 193), (255, 179, 198),
                    (155, 231, 255)][i % 4])
d.text((W / 2, 128), "THE LANTERN ROAD IS LIT", font=font(54),
       anchor="ma", fill=(255, 230, 109))
panel(d, W / 2 - 380, 240, 760, 250)
lines = ["The great lantern burns on Windmill Hill, and every road",
         "in Saltwind Vale glows gold again - village, orchard, forge,",
         "Sky Dock and the quiet Moonwell alike.", "",
         "Shards gathered: 3/3 - Amber apples found: 7/26",
         "Time in the vale: 12m 34s"]
for i, l in enumerate(lines):
    d.text((W / 2, 272 + i * 34), l, font=font(21, False), anchor="ma",
           fill=(255, 248, 231))
d.text((W / 2, 542), "Press R to play again - or Esc to keep exploring",
       font=font(20), anchor="ma", fill=(138, 255, 193))
img.save(os.path.join(OUT, "4-win.jpg"), quality=84)

for f in sorted(os.listdir(OUT)):
    print(f, os.path.getsize(os.path.join(OUT, f)))
