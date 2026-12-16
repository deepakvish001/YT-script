from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os
F = os.path.expanduser("~/.local/share/fonts/")
BI, IT, MD, BD = (F + n for n in ("NotoSans-BoldItalic.ttf", "NotoSans-Italic.ttf", "NotoSans-Medium.ttf", "NotoSans-Bold.ttf"))
CREAM, INK, GOLD, SOFT = (245, 241, 232), (20, 20, 20), (154, 116, 50), (70, 66, 60)
COVER = Image.open("/home/user/YT-script/book/Cover_Front.png").convert("RGB")
OUT = "/home/user/YT-script/book/topmate/"

def spaced(d, xy, text, font, fill, spacing):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill)
        x += d.textlength(ch, font=font) + spacing

def place_cover(canvas, height, x, y):
    w = round(COVER.width * height / COVER.height)
    cov = COVER.resize((w, height), Image.LANCZOS)
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([x + 18, y + 26, x + w + 18, y + height + 26], fill=(0, 0, 0, 120))
    sh = sh.filter(ImageFilter.GaussianBlur(28))
    canvas.paste(sh, (0, 0), sh)
    canvas.paste(cov, (x, y))
    return w

# ---------- cover image 1280x780 (drawn at 2x)
W, H = 2560, 1560
img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)
cw = round(COVER.width * 1240 / COVER.height)
place_cover(img, 1240, W - 150 - cw, (H - 1240) // 2)
x = 150
spaced(d, (x, 175), "EBOOK  ·  211 PAGES  ·  PDF", ImageFont.truetype(BD, 30), GOLD, 6)
t = ImageFont.truetype(BI, 122)
d.text((x, 240), "Decode Your", font=t, fill=INK)
d.text((x, 380), "Coding Interview", font=t, fill=INK)
d.text((x, 560), "Master the Skills, Land Your Dream Job", font=ImageFont.truetype(IT, 46), fill=SOFT)
b = ImageFont.truetype(MD, 40)
items = ["A 4-step method for any coding problem",
         "7 problems solved in full, with practice sets",
         "Tested solutions in Python, C++ and Java",
         "Placements, online assessments, system design and HR"]
y = 690
for it in items:
    d.text((x, y), "•", font=b, fill=GOLD)
    d.text((x + 44, y), it, font=b, fill=INK)
    y += 72
spaced(d, (x, 1235), "DEEPAK VISHWAKARMA", ImageFont.truetype(BI, 48), INK, 8)
d.text((x, 1310), "Founder, Parikshaa AI  ·  Mentor to 10,000+ students", font=ImageFont.truetype(IT, 36), fill=GOLD)
assert d.textlength("Placements, online assessments, system design and HR", font=b) + x + 44 < W - 150 - cw - 60, "text overlaps cover"
img.resize((1280, 780), Image.LANCZOS).save(OUT + "Topmate_Cover_1280x780.png")
img.save(OUT + "Topmate_Cover_2560x1560_HD.png")

# ---------- thumbnail 600x600 (drawn at 2x)
S = 1200
th = Image.new("RGB", (S, S), CREAM)
h = 1020
w = round(COVER.width * h / COVER.height)
place_cover(th, h, (S - w) // 2 - 8, (S - h) // 2 - 12)
th.resize((600, 600), Image.LANCZOS).save(OUT + "Topmate_Thumbnail_600x600.png")
print("ok")
