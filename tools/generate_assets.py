#!/usr/bin/env python3
"""
Generator aset HUD VeyrionID (ItemsAdder). KARTU FISIK TIDAK DISENTUH.
Pakai: python3 tools/generate_assets.py Kartu_Identitas_Veyrion.png itemsadder/contents
Font HUD ada di veyrion:hud/* (tidak pernah menyentuh minecraft:default) -> tidak bocor ke BetterHUD.
Skala: 1 texel = 0.5 px GUI (pas 1:1 piksel layar di GUI scale 2).
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

SRC = sys.argv[1] if len(sys.argv) > 1 else "Kartu_Identitas_Veyrion.png"
OUT = sys.argv[2] if len(sys.argv) > 2 else "itemsadder/contents"
RP = os.path.join(OUT, "veyrion", "resourcepack", "veyrion")
FONT_DIR = os.path.join(RP, "font", "hud")
TEX_DIR = os.path.join(RP, "textures", "hud")
for d in (FONT_DIR, TEX_DIR): os.makedirs(d, exist_ok=True)

T = 2                              # texel per px GUI
CARD_W, CARD_H = 224, 142          # ukuran kartu (px GUI)
ASC_TOP, GLYPH_H = 300, 310        # ascent / tinggi glyph kartu (px GUI)
SCALE_SRC = CARD_W / 1520.0
ROW_YC = [388, 498, 606, 716]      # titik tengah baris pada gambar asli
CHAR_PX = 5                        # lebar huruf (font px); advance = 6
CELL_H = ASC_TOP * T               # tinggi sel sheet teks (texel), dipakai bersama semua baris

img = Image.open(SRC).convert("RGBA")
BG = (255, 250, 240, 255)
d = ImageDraw.Draw(img)
for y0, y1 in [(358, 414), (468, 524), (576, 632), (686, 742)]:
    d.rectangle([742, y0, 1420, y1], fill=BG)          # hapus placeholder nilai
Y0, Y1 = 335, 790
block = img.crop((460, Y0, 1424, Y1))                   # hapus potret, geser blok data ke kiri
d.rectangle([90, Y0, 1060, Y1], fill=BG)
img.alpha_composite(block.crop((0, 0, 1060 - 96, Y1 - Y0)), (96, Y0))

FONT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 8)
def mask(ch):
    m = Image.new("L", (12, 12), 0); md = ImageDraw.Draw(m); md.fontmode = "1"
    md.text((0, -2), ch, font=FONT, fill=255); return m
def draw_glyph(im, ox, oy, ch, col):
    m = mask(ch)
    for yy in range(9):
        for xx in range(CHAR_PX):
            if m.getpixel((xx, yy)):
                im.paste(col, (ox + xx * T, oy + yy * T, ox + xx * T + T, oy + yy * T + T))
def pixel_text(txt, col):
    im = Image.new("RGBA", (len(txt) * 6 * T, 10 * T), (0, 0, 0, 0))
    for i, ch in enumerate(txt): draw_glyph(im, i * 6 * T, 0, ch, col)
    return im

# ---- kartu latar HUD + petunjuk sneak ----
card = img.resize((CARD_W * T, CARD_H * T), Image.LANCZOS)
canvas = Image.new("RGBA", (CARD_W * T, GLYPH_H * T), (0, 0, 0, 0))
canvas.alpha_composite(card, (0, 0))
ht = pixel_text("JONGKOK (SNEAK) UNTUK MENUTUP", (241, 217, 138, 255))
bw, bh = ht.width + 16 * T, ht.height + 6 * T
bx, by = (CARD_W * T - bw) // 2, CARD_H * T + 6 * T
ImageDraw.Draw(canvas).rounded_rectangle([bx, by, bx + bw, by + bh], radius=4 * T,
    fill=(30, 22, 8, 215), outline=(184, 137, 43, 255), width=T)
canvas.alpha_composite(ht, (bx + 8 * T, by + 3 * T))
canvas.save(os.path.join(TEX_DIR, "card_bg.png"))
json.dump({"providers": [{"type": "bitmap", "file": "veyrion:hud/card_bg.png", "ascent": ASC_TOP,
    "height": GLYPH_H, "chars": [""]}]}, open(os.path.join(FONT_DIR, "card_bg.json"), "w"), indent=1)

# ---- sheet teks bersama: sel 10 texel lebar; penanda alpha=3 menjaga lebar tetap ----
CWT = 6 * T - T                     # 10 texel -> advance 6 px GUI
sheet = Image.new("RGBA", (CWT * 16, CELL_H * 6), (0, 0, 0, 0))
chars = []
for r in range(6):
    line = ""
    for c in range(16):
        code = 32 + r * 16 + c
        if code > 126: line += "\u0000"; continue
        line += chr(code)
        draw_glyph(sheet, c * CWT, r * CELL_H, chr(code), (255, 255, 255, 255))
        sheet.putpixel((c * CWT + CWT - 1, r * CELL_H + 9 * T), (255, 255, 255, 3))
    chars.append(line)
sheet.save(os.path.join(TEX_DIR, "text.png"))
asc_list = []
for n, yc in enumerate(ROW_YC, 1):
    a = int(round(ASC_TOP - yc * SCALE_SRC + 3)); asc_list.append(a)
    json.dump({"providers": [{"type": "bitmap", "file": "veyrion:hud/text.png", "ascent": a,
        "height": ASC_TOP, "chars": chars}]}, open(os.path.join(FONT_DIR, f"row{n}.json"), "w"), indent=1)

adv = {}
for b in range(11):
    adv[chr(0xE000 + b)] = -(1 << b); adv[chr(0xE010 + b)] = (1 << b)
json.dump({"providers": [{"type": "space", "advances": adv}]}, open(os.path.join(FONT_DIR, "space.json"), "w"), indent=1)

# ---- pratinjau ----
prev = Image.new("RGBA", canvas.size, (60, 90, 70, 255)); prev.alpha_composite(canvas)
for yc, (t, col) in zip(ROW_YC, [("KYNARO KARAMAZOV", (58,42,16,255)), ("17", (58,42,16,255)),
        ("11/01/2009", (58,42,16,255)), ("ELF", (176,122,26,255))]):
    prev.alpha_composite(pixel_text(t, col), (57 * T, int((yc * SCALE_SRC - 4) * T)))
prev.crop((0, 0, CARD_W * T, (CARD_H + 24) * T)).resize((CARD_W * 4, (CARD_H + 24) * 4), Image.NEAREST).save("tools/preview_hud.png")
print("row ascents", asc_list)
