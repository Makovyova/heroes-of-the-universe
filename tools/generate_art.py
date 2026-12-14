from PIL import Image, ImageDraw
import os

PALETTE = {
    "skin": (224, 172, 105),
    "armor": (120, 120, 140),
    "gold": (230, 190, 60),
    "cloth": (60, 80, 160),
    "dark": (40, 40, 50),
    "green": (80, 180, 80),
    "red": (200, 60, 60),
    "blue": (60, 120, 220),
    "white": (240, 240, 240),
    "bg": (0, 0, 0, 0),
}

def pixel(img, x, y, color):
    img.putpixel((x, y), PALETTE[color])

def draw_humanoid(img, body="armor", head="skin", weapon="dark"):
    # 32x32: голова, тело, ноги, оружие
    for x in range(12, 20):
        for y in range(6, 12):
            pixel(img, x, y, head)
    for x in range(11, 21):
        for y in range(12, 22):
            pixel(img, x, y, body)
    for x in range(12, 15):
        for y in range(22, 30):
            pixel(img, x, y, "dark")
    for x in range(17, 20):
        for y in range(22, 30):
            pixel(img, x, y, "dark")
    # оружие справа
    for y in range(10, 26):
        pixel(img, 22, y, weapon)

def save(img, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path)

if __name__ == "__main__":
    specs = [
        ("guidebook/assets/classes/knight.png", "armor", "skin", "gold"),
        ("guidebook/assets/classes/monk.png", "cloth", "skin", "dark"),
        ("guidebook/assets/classes/rogue.png", "dark", "skin", "armor"),
        ("guidebook/assets/classes/wizard.png", "blue", "skin", "gold"),
        ("guidebook/assets/classes/ninja.png", "dark", "skin", "armor"),
    ]
    for path, body, head, weapon in specs:
        img = Image.new("RGBA", (32, 32), PALETTE["bg"])
        draw_humanoid(img, body, head, weapon)
        save(img, path)