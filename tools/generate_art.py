from PIL import Image
import os

# Палитра в духе NES/FF2: тёмный контур + ограниченный набор цветов
PAL = {
    "outline": (18, 14, 28),
    "skin":    (232, 180, 120),
    "skin_sh": (176, 120, 80),
    "white":   (244, 240, 228),
    "gray":    (130, 132, 148),
    "gray_sh": (86, 88, 104),
    "armor":   (150, 156, 176),
    "gold":    (238, 196, 72),
    "gold_sh": (176, 132, 32),
    "cloth":   (64, 92, 180),
    "cloth_sh":(40, 56, 120),
    "dark":    (44, 42, 60),
    "green":   (88, 184, 88),
    "green_sh":(44, 120, 56),
    "red":     (208, 64, 64),
    "red_sh":  (140, 36, 44),
    "blue":    (64, 128, 224),
    "blue_sh": (32, 72, 152),
    "purple":  (128, 72, 168),
    "purple_sh":(76, 40, 108),
    "orange":  (240, 144, 48),
    "bg":      (0, 0, 0, 0),
}

def new_canvas(w, h):
    return Image.new("RGBA", (w, h), PAL["bg"])

def put(img, x, y, c):
    if 0 <= x < img.width and 0 <= y < img.height:
        img.putpixel((x, y), PAL[c])

def rect(img, x1, y1, x2, y2, c):
    for y in range(y1, y2):
        for x in range(x1, x2):
            put(img, x, y, c)

def hline(img, x1, x2, y, c):
    for x in range(x1, x2):
        put(img, x, y, c)

def outline(img, c="outline"):
    # Добавляет контур по 4 соседям (как в NES-спрайтах)
    src = img.copy()
    for y in range(1, img.height - 1):
        for x in range(1, img.width - 1):
            if src.getpixel((x, y))[3] == 0:
                for dx, dy in ((1,0),(-1,0),(0,1),(0,-1)):
                    if src.getpixel((x+dx, y+dy))[3] != 0:
                        put(img, x, y, c)
                        break

def save(img, path, add_outline=True):
    if add_outline:
        outline(img)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path)

# ---------- БАЗОВЫЕ ФИГУРЫ (32x32) ----------

def draw_class(img, body, body_sh, head="skin", weapon="gold", helm=None, cloak=None):
    # Голова (чиби: крупная)
    rect(img, 11, 5, 21, 15, head)
    rect(img, 11, 12, 21, 15, "skin_sh")          # тень под подбородком
    # Глаз (1 пиксель) — сразу даёт «лицо»
    put(img, 13, 9, "outline"); put(img, 19, 9, "outline")
    # Шлем/волосы
    if helm:
        rect(img, 10, 3, 22, 8, helm)
        rect(img, 10, 8, 12, 14, helm)
        rect(img, 20, 8, 22, 14, helm)
    # Торс (трапеция)
    rect(img, 10, 15, 22, 25, body)
    rect(img, 9, 17, 11, 23, body)               # плечи
    rect(img, 21, 17, 23, 23, body)
    rect(img, 10, 22, 22, 25, body_sh)           # тень/пояс
    # Ноги и сапоги
    rect(img, 11, 25, 15, 30, "dark")
    rect(img, 17, 25, 21, 30, "dark")
    rect(img, 11, 29, 15, 31, "gray_sh")
    rect(img, 17, 29, 21, 31, "gray_sh")
    # Плащ (опционально)
    if cloak:
        rect(img, 8, 16, 10, 29, cloak)
        rect(img, 22, 16, 24, 29, cloak)
    # Оружие справа (замах)
    for y in range(10, 26):
        put(img, 24, y, weapon)
    put(img, 24, 10, "white")                    # блик на клинке
    rect(img, 23, 22, 26, 24, "gold_sh")         # гарда

def draw_boss(img, body, body_sh, head="skin", weapon="gold", accent="red", helm=None, horns=False, cloak=None):
    # 48x48: чиби-босс
    rect(img, 16, 6, 32, 20, head)
    rect(img, 16, 16, 32, 20, "skin_sh")
    put(img, 19, 12, "red"); put(img, 29, 12, "red")  # красные глаза босса
    if helm:
        rect(img, 14, 3, 34, 10, helm)
        rect(img, 14, 10, 17, 19, helm)
        rect(img, 31, 10, 34, 19, helm)
    if horns:
        rect(img, 14, 1, 18, 6, accent)
        rect(img, 30, 1, 34, 6, accent)
    # Торс
    rect(img, 14, 20, 34, 34, body)
    rect(img, 12, 23, 16, 32, body)               # плечи
    rect(img, 32, 23, 36, 32, body)
    rect(img, 14, 30, 34, 34, body_sh)
    # Руки/перчатки
    rect(img, 10, 26, 14, 34, body_sh)
    rect(img, 34, 26, 38, 34, body_sh)
    # Ноги
    rect(img, 16, 34, 22, 46, "dark")
    rect(img, 26, 34, 32, 46, "dark")
    rect(img, 16, 43, 22, 47, "gray_sh")
    rect(img, 26, 43, 32, 47, "gray_sh")
    if cloak:
        rect(img, 8, 20, 12, 44, cloak)
        rect(img, 36, 20, 40, 44, cloak)
    # Оружие/посох
    for y in range(8, 40):
        put(img, 40, y, weapon)
    put(img, 40, 8, "white")
    rect(img, 38, 16, 43, 19, "gold_sh")

def draw_slime(img, body="green", body_sh="green_sh", eyes="outline"):
    # 48x48 капля с бликом и глазами
    for x in range(10, 38):
        for y in range(16, 46):
            dx = x - 24
            dy = y - 34
            if (dx*dx)/196 + (dy*dy)/144 <= 1:
                put(img, x, y, body)
    # Тень снизу и блик
    for x in range(14, 34):
        put(img, x, 44, body_sh)
    rect(img, 18, 22, 22, 26, "white")
    rect(img, 20, 30, 24, 34, eyes)
    rect(img, 28, 30, 32, 34, eyes)

def draw_item(img, kind="potion", color="red", color_sh="red_sh"):
    if kind == "potion":
        rect(img, 6, 2, 10, 4, "gray")
        rect(img, 4, 5, 12, 14, color)
        rect(img, 4, 5, 12, 6, "white")      # блик
        rect(img, 4, 12, 12, 14, color_sh)   # тень
    elif kind == "blade":
        for y in range(1, 12):
            put(img, 8, y, color)
        put(img, 8, 1, "white")
        rect(img, 6, 11, 11, 13, "gold_sh")
        rect(img, 7, 13, 10, 16, "dark")
    elif kind == "shield":
        rect(img, 4, 2, 12, 13, color)
        rect(img, 6, 4, 10, 11, "gold_sh")
        rect(img, 4, 11, 12, 14, color_sh)

# ---------- СБОРКА ----------

if __name__ == "__main__":
    # 5 классов
    classes = [
        ("knight",  "armor", "gray_sh", "skin", "gold", "armor", None),
        ("monk",    "cloth", "cloth_sh","skin", "dark", None,    None),
        ("rogue",   "dark",  "outline", "skin", "gray", None,    "dark"),
        ("wizard",  "blue",  "blue_sh", "skin", "gold", None,    "purple"),
        ("ninja",   "dark",  "outline", "skin", "armor", "dark", None),
    ]
    for name, body, body_sh, head, weapon, helm, cloak in classes:
        img = new_canvas(32, 32)
        draw_class(img, body, body_sh, head, weapon, helm, cloak)
        save(img, f"guidebook/assets/classes/{name}.png")

    # 7 боссов
    bosses = [
        ("barbarian",     "armor",  "gray_sh",  "skin",  "orange", "red",    "armor", True,  "red"),
        ("knight_boss",   "gold",   "gold_sh",  "skin",  "white",  "blue",   "gold",  False, "blue"),
        ("vampire",       "dark",   "outline",  "white", "red",    "purple", None,   False, "purple"),
        ("cultist",       "purple", "purple_sh","skin",  "gold",   "dark",   "purple",False, "dark"),
        ("mage_phase1",   "blue",   "blue_sh",  "skin",  "gold",   "blue",   None,   False, "blue"),
    ]
    for name, body, body_sh, head, weapon, accent, helm, horns, cloak in bosses:
        img = new_canvas(48, 48)
        draw_boss(img, body, body_sh, head, weapon, accent, helm, horns, cloak)
        save(img, f"guidebook/assets/bosses/{name}.png")

    # Слизь и Биомасса — отдельные каплевидные силуэты
    img = new_canvas(48, 48); draw_slime(img, "green", "green_sh"); save(img, "guidebook/assets/bosses/slime.png")
    img = new_canvas(48, 48); draw_slime(img, "purple", "purple_sh", "gold"); save(img, "guidebook/assets/bosses/biomass_phase2.png")

    # 8 расходников
    items = [
        ("potion_hp", "potion", "red", "red_sh"),
        ("potion_mp", "potion", "blue", "blue_sh"),
        ("potion_hp_big", "potion", "red", "red_sh"),
        ("potion_mp_big", "potion", "blue", "blue_sh"),
        ("elixir", "potion", "gold", "gold_sh"),
        ("antidote", "potion", "green", "green_sh"),
        ("smoke_bomb", "potion", "dark", "outline"),
        ("return_stone", "potion", "white", "gray"),
    ]
    for name, kind, color, color_sh in items:
        img = new_canvas(16, 16)
        draw_item(img, kind, color, color_sh)
        save(img, f"guidebook/assets/items/{name}.png")