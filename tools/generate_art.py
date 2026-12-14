from PIL import Image, ImageDraw
import os

W, H = 1600, 1100
TILE_W, TILE_H = 48, 24

# Голубой фон-океан + яркие тайлы (как на референсе)
COL = {
    "ocean":    (36, 114, 196),
    "ocean_dk": (24, 80, 148),
    "grass":    (86, 190, 104),
    "grass_sh": (52, 146, 76),
    "sand":     (230, 214, 160),
    "forest":   (34, 130, 66),
    "mountain": (138, 138, 156),
    "cave":     (74, 64, 92),
    "castle":   (176, 160, 190),
    "road":     (236, 214, 170),
    "marker":   (250, 208, 72),
    "boss":     (214, 64, 64),
    "text":     (250, 248, 240),
    "outline":  (24, 20, 36),
}

img = Image.new("RGBA", (W, H), COL["ocean"])
d = ImageDraw.Draw(img)

# Лёгкие волны на фоне
for y in range(0, H, 24):
    d.line([(0, y), (W, y)], fill=COL["ocean_dk"], width=1)

def iso(gx, gy):
    return (800 + (gx - gy) * TILE_W // 2, 140 + (gx + gy) * TILE_H // 2)

def diamond(cx, cy, w, h, fill, outline=None):
    pts = [(cx, cy - h//2), (cx + w//2, cy), (cx, cy + h//2), (cx - w//2, cy)]
    d.polygon(pts, fill=fill, outline=outline)

# Остров: сетка травы 0..9
for gx in range(0, 10):
    for gy in range(0, 11):
        cx, cy = iso(gx, gy)
        diamond(cx, cy, TILE_W, TILE_H, COL["grass"], COL["grass_sh"])

# Локации
locs = [
    ("L-01", 2, 2, "castle", "Город"),
    ("L-02", 5, 1, "forest", "Лес"),
    ("L-03", 4, 4, "grass",  "Равнины"),
    ("L-04", 7, 3, "castle", "Замок 1"),
    ("L-05", 3, 6, "mountain","Горы"),
    ("L-06", 6, 6, "cave",   "Пещеры"),
    ("L-07", 8, 6, "castle", "Замок 2"),
    ("L-08", 5, 9, "cave",   "Пещеры финал"),
    ("L-09", 8, 9, "castle", "Замок финал"),
]

edges = [("L-01","L-02"),("L-02","L-03"),("L-03","L-04"),
         ("L-04","L-05"),("L-05","L-06"),("L-06","L-07"),
         ("L-07","L-08"),("L-08","L-09")]

pos = {lid: iso(gx, gy) for lid, gx, gy, *_ in locs}
for a, b in edges:
    d.line([pos[a], pos[b]], fill=COL["road"], width=6)

for lid, gx, gy, typ, label in locs:
    cx, cy = iso(gx, gy)
    diamond(cx, cy, TILE_W, TILE_H, COL[typ], COL["outline"])
    d.ellipse([cx-9, cy-9, cx+9, cy+9], fill=COL["marker"], outline=COL["outline"])
    d.text((cx+12, cy-6), f"{lid} {label}", fill=COL["text"])

bosses = [("B-01","L-03"),("B-02","L-04"),("B-03","L-05"),
          ("B-04","L-07"),("B-05","L-08"),("B-06a","L-09"),("B-06b","L-09")]
for bid, lid in bosses:
    cx, cy = pos[lid]
    d.ellipse([cx-6, cy-22, cx+6, cy-10], fill=COL["boss"], outline=COL["outline"])
    d.text((cx+8, cy-24), bid, fill=COL["text"])

os.makedirs("guidebook/assets/map", exist_ok=True)
img.save("guidebook/assets/map/world_map.png")