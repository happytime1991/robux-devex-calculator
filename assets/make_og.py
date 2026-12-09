from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os

W, H = 1200, 630
img = Image.new("RGB", (W, H), (8, 11, 19))
d = ImageDraw.Draw(img)

# soft glows
glow = Image.new("RGB", (W, H), (0, 0, 0))
g = ImageDraw.Draw(glow)
g.ellipse([-260, -360, 620, 300], fill=(26, 84, 58))
g.ellipse([620, -320, 1500, 260], fill=(30, 44, 96))
g.ellipse([280, 420, 980, 900], fill=(14, 24, 44))
glow = glow.filter(ImageFilter.GaussianBlur(150))
img = Image.blend(img, Image.blend(img, glow, 0.55), 1.0)
d = ImageDraw.Draw(img)

BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
f_logo = ImageFont.truetype(BOLD, 34)
f_big = ImageFont.truetype(BOLD, 84)
f_mid = ImageFont.truetype(BOLD, 40)
f_sub = ImageFont.truetype(REG, 28)
f_pill = ImageFont.truetype(BOLD, 24)
f_small = ImageFont.truetype(REG, 22)

MINT = (124, 245, 168)
BLUE = (139, 167, 255)
TEXT = (233, 238, 249)
MUTED = (150, 163, 187)

# logo mark
d.rounded_rectangle([80, 66, 134, 120], radius=15, fill=(18, 30, 28), outline=(46, 92, 70), width=2)
d.text((99, 78), "R", font=f_logo, fill=MINT)
d.text((148, 76), "Robux", font=f_logo, fill=TEXT)
w_robux = d.textlength("Robux", font=f_logo)
d.text((148 + w_robux, 76), "Calc", font=f_logo, fill=MINT)

# headline
d.text((80, 176), "Robux to USD", font=f_big, fill=TEXT)
d.text((80, 268), "Calculator", font=f_big, fill=MINT)

# formula line
d.text((82, 382), "R$ × $0.0038  =  your cash-out value", font=f_sub, fill=MUTED)

# stat pills
pills = [("$0.0038 / R$", MINT), ("30% fee", BLUE), ("30,000 R$ min", TEXT)]
x = 80
for label, color in pills:
    tw = d.textlength(label, font=f_pill)
    bw = tw + 46
    d.rounded_rectangle([x, 470, x + bw, 522], radius=26, fill=(21, 29, 46), outline=(52, 64, 88), width=2)
    d.text((x + 23, 483), label, font=f_pill, fill=color)
    x += bw + 16

d.text((80, 556), "DevEx · 30% marketplace tax · payout eligibility · USD / KRW / EUR / JPY / GBP",
       font=f_small, fill=(110, 125, 148))

# right-side card mock
card_x0, card_y0, card_x1, card_y1 = 760, 150, 1120, 430
d.rounded_rectangle([card_x0, card_y0, card_x1, card_y1], radius=22, fill=(17, 24, 39), outline=(44, 56, 78), width=2)
d.rounded_rectangle([card_x0 + 26, card_y0 + 26, card_x1 - 26, card_y0 + 150], radius=16,
                    fill=(22, 44, 38), outline=(58, 122, 88), width=2)
d.text((card_x0 + 46, card_y0 + 42), "30,000 R$", font=ImageFont.truetype(REG, 24), fill=MUTED)
d.text((card_x0 + 46, card_y0 + 74), "$114.00", font=ImageFont.truetype(BOLD, 56), fill=MINT)
rows = [("DevEx US 18+", "$162.00"), ("Purchase value", "$249.99")]
y = card_y0 + 176
for label, value in rows:
    d.text((card_x0 + 46, y + 6), label, font=ImageFont.truetype(REG, 23), fill=MUTED)
    tv = d.textlength(value, font=ImageFont.truetype(BOLD, 26))
    d.text((card_x1 - 46 - tv, y), value, font=ImageFont.truetype(BOLD, 26), fill=TEXT)
    y += 52

os.makedirs("projects/robux-devex-calculator/assets", exist_ok=True)
img.save("projects/robux-devex-calculator/assets/og-image.png", optimize=True)
print("saved", img.size)
