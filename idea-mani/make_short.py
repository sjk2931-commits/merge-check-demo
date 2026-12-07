"""Render a draft YouTube Short (1080x1920) for Idea Mani: Short 1 (onion).
Original cartoon visuals drawn with PIL; Tamil captions; no voice (added later)."""
import math, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
OUT = sys.argv[1]
FONT_B = "/usr/share/fonts/truetype/noto/NotoSansTamil-Bold.ttf"
f_cap = ImageFont.truetype(FONT_B, 64, layout_engine=ImageFont.Layout.RAQM)
f_title = ImageFont.truetype(FONT_B, 58, layout_engine=ImageFont.Layout.RAQM)
f_small = ImageFont.truetype(FONT_B, 40, layout_engine=ImageFont.Layout.RAQM)

NAVY, NAVY2 = (14, 22, 58), (32, 48, 110)
YEL, YEL2 = (255, 214, 40), (255, 240, 150)
WHITE, BLACK = (255, 255, 255), (15, 15, 20)

# (seconds, caption, mani expression, prop scene)
SCENES = [
    (4.5, "ஒரு ஐடியா, ஒரு உண்மை! வெங்காயம் நறுக்கும்போது ஏன் கண்ணீர் வருது?", "cry", "onion"),
    (7.0, "வெங்காயத்துக்குள்ள சின்னச் சின்ன செல்கள்ல சல்ஃபர் கெமிக்கல்ஸ் இருக்கு. கத்தி பட்டதும், செல்கள் உடைஞ்சிடும்.", "think", "cells"),
    (7.0, "உடைஞ்ச செல்கள்ல இருந்து ஒரு வாயு உருவாகுது — அது நேரா உங்க கண்ணுக்கு பறந்து வருது!", "shock", "gas"),
    (6.5, "கண் அதை ஆபத்துன்னு நினைச்சு கண்ணீரால கழுவுது. நீங்க அழல, கண் க்ளீன் பண்ணுது!", "happy", "eye"),
    (7.0, "டிப்ஸ்: வெங்காயத்தை 15 நிமிஷம் ஃப்ரிட்ஜ்ல வச்சு, கூர்மையான கத்தியால நறுக்குங்க!", "happy", "fridge"),
    (4.5, "அடுத்த தடவை யாராவது கேட்டா — வெங்காயம் நறுக்கும்போது ஏன் கண்ணீர் வருது...", "think", "onion"),
]


def bg(d, t):
    for y in range(0, H, 8):
        k = y / H
        c = tuple(int(NAVY[i] * (1 - k) + NAVY2[i] * k) for i in range(3))
        d.rectangle([0, y, W, y + 8], fill=c)
    # drifting idea sparkles
    for i in range(14):
        x = (i * 137 + t * 25 * (1 + i % 3)) % W
        y = (i * 251 + t * 12) % (H * 0.55)
        r = 4 + i % 4
        d.ellipse([x - r, y - r, x + r, y + r], fill=(90, 110, 200))


def mani(d, cx, cy, t, expr, talking, scale=1.0):
    s = scale
    glow = 0.5 + 0.5 * math.sin(t * 6)
    gr = int(190 * s + 14 * glow)
    d.ellipse([cx - gr, cy - gr, cx + gr, cy + gr], fill=(70, 70, 40))
    r = int(165 * s)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=YEL, outline=BLACK, width=8)
    d.ellipse([cx - r * 0.55, cy - r * 0.75, cx - r * 0.15, cy - r * 0.4], fill=YEL2)
    # neck + screw base
    nw = int(80 * s)
    d.polygon([(cx - nw, cy + r * 0.8), (cx + nw, cy + r * 0.8), (cx + nw * 0.8, cy + r * 1.15), (cx - nw * 0.8, cy + r * 1.15)], fill=YEL, outline=BLACK)
    for i in range(3):
        y0 = cy + r * 1.15 + i * 28 * s
        d.rounded_rectangle([cx - nw * 0.8, y0, cx + nw * 0.8, y0 + 26 * s], radius=10, fill=(150, 155, 165), outline=BLACK, width=5)
    d.ellipse([cx - 25 * s, cy + r * 1.15 + 82 * s, cx + 25 * s, cy + r * 1.15 + 112 * s], fill=BLACK)
    # glasses + eyes
    ey = cy - 20 * s
    for ex in (cx - 62 * s, cx + 62 * s):
        er = 48 * s
        d.ellipse([ex - er, ey - er, ex + er, ey + er], fill=WHITE, outline=BLACK, width=8)
        if expr == "shock":
            pr = 12 * s
        else:
            pr = 20 * s
        blink = (t % 3.2) < 0.12
        if blink:
            d.line([ex - 25 * s, ey, ex + 25 * s, ey], fill=BLACK, width=8)
        else:
            d.ellipse([ex - pr, ey - pr + 4, ex + pr, ey + pr + 4], fill=BLACK)
    d.line([cx - 14 * s, ey, cx + 14 * s, ey], fill=BLACK, width=8)
    # eyebrows
    if expr == "think":
        d.line([cx + 30 * s, ey - 75 * s, cx + 100 * s, ey - 95 * s], fill=BLACK, width=9)
    elif expr == "shock":
        d.arc([cx - 110 * s, ey - 110 * s, cx - 20 * s, ey - 60 * s], 200, 340, fill=BLACK, width=9)
        d.arc([cx + 20 * s, ey - 110 * s, cx + 110 * s, ey - 60 * s], 200, 340, fill=BLACK, width=9)
    # mouth
    my = cy + 75 * s
    open_ = talking and int(t * 7) % 2 == 0
    if expr == "cry":
        d.arc([cx - 45 * s, my, cx + 45 * s, my + 50 * s], 200, 340, fill=BLACK, width=9)
        for k, ex in enumerate((cx - 62 * s, cx + 62 * s)):
            ty = ey + 50 * s + ((t * 220 + k * 60) % 160)
            d.ellipse([ex - 12, ty, ex + 12, ty + 30], fill=(90, 180, 255))
    elif expr == "shock" or open_:
        h = 50 * s if expr == "shock" else 34 * s
        d.ellipse([cx - 30 * s, my - h / 2, cx + 30 * s, my + h / 2], fill=(120, 30, 40), outline=BLACK, width=6)
    else:
        d.arc([cx - 55 * s, my - 40 * s, cx + 55 * s, my + 30 * s], 20, 160, fill=BLACK, width=9)


def onion(d, x, y, sc=1.0, cut=False):
    r = 130 * sc
    d.ellipse([x - r, y - r, x + r, y + r], fill=(170, 80, 160), outline=BLACK, width=7)
    for k in (0.75, 0.5, 0.25):
        d.arc([x - r * k, y - r, x + r * k, y + r], 270 - 80, 270 + 80, fill=(120, 40, 110), width=5)
    d.polygon([(x - 18, y - r + 5), (x + 18, y - r + 5), (x, y - r - 60 * sc)], fill=(90, 170, 70), outline=BLACK)
    if cut:
        d.line([x - r - 40, y + 10, x + r + 40, y - 10], fill=WHITE, width=8)


def knife(d, x, y, ang):
    L = 230
    ca, sa = math.cos(ang), math.sin(ang)
    pts = [(x, y), (x + L * ca, y + L * sa), (x + L * ca - 40 * sa, y + L * sa + 40 * ca), (x - 40 * sa, y + 40 * ca)]
    d.polygon(pts, fill=(210, 215, 225), outline=BLACK)
    d.line([x, y, x - 110 * ca, y - 110 * sa], fill=(110, 60, 30), width=34)


def gas(d, x0, y0, x1, y1, t):
    for i in range(7):
        p = ((t * 0.45) + i / 7) % 1
        x = x0 + (x1 - x0) * p + 30 * math.sin(p * 12 + i)
        y = y0 + (y1 - y0) * p
        r = 26 + 18 * p
        d.ellipse([x - r, y - r, x + r, y + r], fill=(140, 220, 120), outline=(60, 140, 60), width=4)


def eye(d, x, y, t, tears=True):
    d.ellipse([x - 150, y - 80, x + 150, y + 80], fill=WHITE, outline=BLACK, width=8)
    d.ellipse([x - 55, y - 55, x + 55, y + 55], fill=(70, 120, 60))
    d.ellipse([x - 25, y - 25, x + 25, y + 25], fill=BLACK)
    if tears:
        for k in range(3):
            ty = y + 90 + ((t * 260 + k * 110) % 330)
            tx = x - 90 + k * 90
            d.polygon([(tx, ty - 26), (tx - 16, ty + 6), (tx + 16, ty + 6)], fill=(90, 180, 255))
            d.ellipse([tx - 16, ty - 8, tx + 16, ty + 22], fill=(90, 180, 255))


def fridge(d, x, y):
    d.rounded_rectangle([x - 150, y - 230, x + 150, y + 230], radius=30, fill=(225, 235, 245), outline=BLACK, width=8)
    d.line([x - 150, y - 60, x + 150, y - 60], fill=BLACK, width=6)
    d.rounded_rectangle([x + 100, y - 180, x + 115, y - 100], radius=6, fill=BLACK)
    d.rounded_rectangle([x + 100, y - 20, x + 115, y + 80], radius=6, fill=BLACK)
    for a in range(3):
        ang = a * math.pi / 3
        d.line([x - 100 - 25 * math.cos(ang), y - 180 - 25 * math.sin(ang), x - 100 + 25 * math.cos(ang), y - 180 + 25 * math.sin(ang)], fill=(80, 140, 230), width=6)


def prop_scene(d, scene, t, lt):
    px, py = 540, 1060
    if scene == "onion":
        onion(d, px, py, 1.1 + 0.05 * math.sin(t * 5))
        knife(d, px + 120, py - 230 + 40 * math.sin(t * 6), 2.3)
    elif scene == "cells":
        for i in range(4):
            for j in range(3):
                x, y = px - 270 + i * 180, py - 160 + j * 160
                broken = lt > 3.0 and (i + j) % 2 == 0
                d.ellipse([x - 70, y - 70, x + 70, y + 70], fill=(200, 140, 210), outline=BLACK, width=6)
                d.ellipse([x - 20, y - 20, x + 20, y + 20], fill=(250, 230, 90))
                if broken:
                    d.line([x - 60, y - 40, x + 10, y + 5, x - 20, y + 60], fill=BLACK, width=7)
        if lt > 2.6:
            knife(d, px + 330 - (lt - 2.6) * 200, py - 50, 3.14)
    elif scene == "gas":
        onion(d, 260, 1180, 0.8, cut=True)
        eye(d, 780, 900, t, tears=False)
        gas(d, 300, 1100, 760, 920, t)
    elif scene == "eye":
        eye(d, 540, 1000, t, tears=True)
    elif scene == "fridge":
        fridge(d, 360, 1050)
        onion(d, 360, 1130, 0.45)
        knife(d, 760, 900, 1.9)
        d.text((600, 1150), "15 நிமிஷம்!", font=f_small, fill=YEL)


def caption(d, text):
    for size in (64, 58, 52, 48):
        f = ImageFont.truetype(FONT_B, size, layout_engine=ImageFont.Layout.RAQM)
        words, lines, cur = text.split(" "), [], ""
        for w in words:
            test = (cur + " " + w).strip()
            if d.textlength(test, font=f) > W - 260:
                lines.append(cur)
                cur = w
            else:
                cur = test
        lines.append(cur)
        if len(lines) <= 4:
            break
    lh = int(size * 1.45)
    top = 1290
    d.rounded_rectangle([60, top - 30, W - 140, top + lh * len(lines) + 20], radius=36, fill=(0, 0, 0, 170))
    for i, ln in enumerate(lines):
        tw = d.textlength(ln, font=f)
        d.text(((W - 80 - tw) / 2, top + i * lh), ln, font=f, fill=WHITE, stroke_width=4, stroke_fill=BLACK)


def frame(t, si, lt):
    dur, cap, expr, scene = SCENES[si]
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img, "RGBA")
    bg(d, t)
    # title bar
    d.rounded_rectangle([40, 70, W - 40, 190], radius=40, fill=YEL)
    title = "ஐடியா மணி — ஏன்?"
    tw = d.textlength(title, font=f_title)
    d.text(((W - tw) / 2, 82), title, font=f_title, fill=NAVY)
    # Mani (top), scene props (middle)
    bob = 14 * math.sin(t * 4)
    pop = min(1.0, 0.7 + lt * 1.5)  # small pop-in each scene
    mani(d, 540, 400 + bob, t, expr, talking=True, scale=0.72 * pop)
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    prop_scene(ImageDraw.Draw(layer, "RGBA"), scene, t, lt)
    img.paste(layer, (0, -90), layer)
    d = ImageDraw.Draw(img, "RGBA")
    caption(d, cap)
    # progress bar
    total = sum(s[0] for s in SCENES)
    d.rectangle([0, H - 14, W * t / total, H], fill=YEL)
    return img


def main():
    total = sum(s[0] for s in SCENES)
    n = int(total * FPS)
    ff = subprocess.Popen([
        "ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-f", "lavfi", "-i", ding_filter(),
        "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", "-preset", "medium",
        "-c:a", "aac", "-shortest", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
    starts = []
    acc = 0
    for s in SCENES:
        starts.append(acc)
        acc += s[0]
    for i in range(n):
        t = i / FPS
        si = max(k for k in range(len(SCENES)) if starts[k] <= t)
        ff.stdin.write(frame(t, si, t - starts[si]).tobytes())
    ff.stdin.close()
    ff.wait()


def ding_filter():
    # original synthesized "ting" at each scene change + the reveal; silence elsewhere
    total = sum(s[0] for s in SCENES)
    times, acc = [], 0
    for s in SCENES:
        times.append(acc)
        acc += s[0]
    terms = "+".join(f"if(gte(t,{a:.2f})*lt(t,{a + 0.6:.2f}),0.35*sin(2*PI*1568*(t-{a:.2f}))*exp(-7*(t-{a:.2f})),0)" for a in times)
    return f"aevalsrc='{terms}':s=44100:d={total}"


if __name__ == "__main__":
    main()
