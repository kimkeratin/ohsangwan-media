"""고퀄 픽셀 시연(무음, 20초): 손으로 다듬은 해마 스프라이트(135x240 그림층 x8) + 픽셀 글꼴 UI층(270x480 x4)."""
import sys, os, math, random, subprocess
from functools import lru_cache
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sprite_seahorse import build
from PIL import Image, ImageDraw, ImageFont
AW, AH, AS = 135, 240, 8      # 그림층
UW, UH, US = 270, 480, 4      # 글자층
FPS, STEP, DUR = 30, 1 / 12, 20.0
FONT = ImageFont.truetype("/usr/share/fonts/opentype/unifont/unifont.otf", 16)
ORANGE, CREAM = (255, 154, 60), (255, 226, 184)
PINK, PINKB = (255, 143, 177), (255, 214, 228)
BABY, BABYB = (255, 207, 122), (255, 240, 200)
rnd = random.Random(4)
BUB = [(rnd.randrange(4, 130), rnd.randrange(20, 205), rnd.uniform(4, 10)) for _ in range(14)]

@lru_cache(None)
def spr(col=ORANGE, bel=CREAM, bulge=1.0, eye="open", flip=False, scale=1.0):
    im = build(col, bel, round(bulge, 2), eye)
    if flip: im = im.transpose(Image.FLIP_LEFT_RIGHT)
    if scale != 1.0: im = im.resize((max(1, int(64 * scale)), max(1, int(96 * scale))), Image.NEAREST)
    return im

def background(t):
    bg = Image.new("RGBA", (AW, AH)); d = ImageDraw.Draw(bg)
    bands = [(0, (111, 227, 240)), (30, (85, 208, 230)), (70, (63, 184, 218)), (120, (44, 156, 203)), (170, (31, 130, 184)), (205, (23, 106, 160))]
    for i, (y, c) in enumerate(bands):
        d.rectangle([0, y, AW, bands[i + 1][0] if i + 1 < len(bands) else AH], fill=c)
    ov = Image.new("RGBA", (AW, AH), (0, 0, 0, 0)); do = ImageDraw.Draw(ov)
    for k, x in enumerate((14, 52, 92)):
        a = int(30 + 14 * math.sin(t * 1.3 + k))
        do.polygon([(x, 0), (x + 10, 0), (x + 34, 205), (x + 22, 205)], fill=(255, 255, 255, a))
    bg.alpha_composite(ov); d = ImageDraw.Draw(bg)
    d.rectangle([0, 212, AW, AH], fill=(232, 201, 142))
    for x in range(0, AW, 6): d.point((x, 212 + (x // 6 % 2)), fill=(201, 165, 106))
    for x, y in [(30, 226), (70, 232), (110, 222)]: d.rectangle([x, y, x + 3, y + 1], fill=(214, 180, 120))
    for kx, ph in ((6, 0), (16, 1.2), (120, .6), (128, 2.0)):
        for k in range(34):
            y = 212 - k * 3; x = kx + int(2 * math.sin(k * .45 + t * 2 + ph) * (k / 34))
            d.rectangle([x, y, x + 2, y + 2], fill=(46, 154, 106)); d.point((x + 3, y + 1), fill=(30, 110, 76))
    for bx, by, sp in BUB:
        y = int((by - t * sp * 2) % 200) + 6
        d.rectangle([bx, y, bx + 2, y + 2], outline=(230, 250, 255))
    return bg

def put(bg, im, cx, cy):  # 스프라이트 중심 좌표로 붙이기
    bg.alpha_composite(im, (int(cx - im.width / 2), int(cy - im.height / 2)))

def heart(bg, x, y):
    d = ImageDraw.Draw(bg)
    for dy, row in enumerate([".XX.XX.", "XXXXXXX", "XXXXXXX", ".XXXXX.", "..XXX..", "...X..."]):
        for dx, ch in enumerate(row):
            if ch == "X": d.point((x + dx, y + dy), fill=(255, 90, 138))
    d.point((x + 1, y + 1), fill=(255, 200, 215))

def egg(bg, x, y):
    d = ImageDraw.Draw(bg); d.rectangle([x, y, x + 2, y + 2], fill=(255, 181, 71)); d.point((x, y), fill=(255, 230, 170)); d.point((x + 2, y + 2), fill=(200, 120, 40))

def burst(bg, x, y, k):
    d = ImageDraw.Draw(bg)
    for a in range(0, 360, 45):
        r0, r1 = 6 + k * 4, 10 + k * 6
        d.line([(x + r0 * math.cos(math.radians(a)), y + r0 * math.sin(math.radians(a))), (x + r1 * math.cos(math.radians(a)), y + r1 * math.sin(math.radians(a)))], fill=(255, 255, 255), width=1)

# ── 글자층 ──
def text(ui, x, y, s, col, size=1, center=False, shadow=True):
    tw = int(FONT.getlength(s)); m = Image.new("L", (tw + 2, 18), 0); dm = ImageDraw.Draw(m); dm.fontmode = "1"; dm.text((0, 0), s, font=FONT, fill=255)
    if size > 1: m = m.resize((m.width * size, m.height * size), Image.NEAREST)
    x0 = x - m.width // 2 if center else x
    if shadow:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1), (1, 1)):
            ui.paste((20, 18, 40, 255), (x0 + dx, y + dy), m)
    ui.paste(col + (255,), (x0, y), m)

def dialog(ui, l1, l2, t, t0):
    d = ImageDraw.Draw(ui)
    d.rectangle([10, 400, 259, 466], fill=(20, 18, 42, 235)); d.rectangle([10, 400, 259, 466], outline=(255, 255, 255)); d.rectangle([12, 402, 257, 464], outline=(90, 80, 160))
    n = int((t - t0) * 14)
    s1, s2 = l1[:max(0, n)], l2[:max(0, n - len(l1))]
    if s1: text(ui, 135 - int(FONT.getlength(l1)) // 2, 412, s1, (255, 255, 255), shadow=False)
    if s2: text(ui, 135 - int(FONT.getlength(l2)) // 2, 436, s2, (255, 225, 77), shadow=False)
    if n > len(l1) + len(l2) and int(t * 3) % 2: text(ui, 244, 450, "▼", (255, 255, 255), shadow=False)

def ui_layer(t, extra):
    ui = Image.new("RGBA", (UW, UH), (0, 0, 0, 0))
    text(ui, 135, 16, "새끼를 낳는 건", (255, 255, 255), center=True)
    text(ui, 135, 38, "아빠 해마?", (255, 225, 77), size=2, center=True)
    extra(ui); return ui

NES = [(0,0,0),(252,252,252),(188,188,188),(124,124,124),(60,188,252),(0,120,248),(0,88,248),(104,136,252),(164,228,252),(0,232,216),(88,216,84),(0,168,0),(0,120,0),
       (248,184,0),(252,160,68),(228,92,16),(248,120,88),(248,56,0),(248,164,192),(248,120,248),(172,124,0),(240,208,176),(252,224,168),(248,216,120),(136,20,0),(80,48,0)]

def eight(bg):
    pal = Image.new('P', (1, 1)); flat = [c for rgb in NES for c in rgb]; pal.putpalette(flat + [0] * (768 - len(flat)))
    sm = bg.convert('RGB').resize((68, 120), Image.BOX).quantize(palette=pal, dither=Image.Dither.NONE).convert('RGBA')
    return sm.resize((1088, 1920), Image.NEAREST).crop((4, 0, 1084, 1920))

def frame(T, bits=16):
    t = int(T / STEP) * STEP; bob = 1 if int(t * 4) % 2 else 0
    bg = background(t); ex = lambda ui: None
    if t < 4:
        put(bg, spr(scale=1.15), 72, 118 + bob)
        ex = lambda ui: dialog(ui, "바다 숲의 아빠 해마,", "배가 유난히 볼록하죠?", t, .4)
    elif t < 8:
        k = t - 4; sp = int(3 * math.sin(k * 5))
        put(bg, spr(PINK, PINKB, eye="happy" if int(k * 2) % 2 else "open"), 40, 122 + sp)
        put(bg, spr(flip=True, eye="happy" if int(k * 2) % 2 else "open"), 98, 122 - sp)
        if int(k * 3) % 2: heart(bg, 64, 70 - int(k * 3))
        ex = lambda ui: dialog(ui, "짝짓기 춤을 추던 엄마가", "알을 아빠 배에 쏙!", t, 4.2)
    elif t < 12:
        k = (t - 8) / 4
        put(bg, spr(PINK, PINKB), 38, 122)
        put(bg, spr(flip=True, bulge=1.0 + .25 * k), 100, 122)
        for i in range(9):
            p = min(1, max(0, k * 1.7 - i * .09))
            if 0 < p < 1:
                ex_ = int(52 + (88 - 52) * p) + (i % 3) * 2; ey = int(132 - math.sin(p * math.pi) * 16) + (i // 3) * 2
                egg(bg, ex_, ey)
        ex = lambda ui: dialog(ui, "알 수백 개를 넘겨받은", "아빠가 2~4주 품어요", t, 8.2)
    elif t < 16:
        k = (t - 12) / 4
        put(bg, spr(bulge=round(1.25 + .08 * math.sin(t * 6), 2), scale=1.15), 72, 118 + bob)
        def ex(ui, k=k):
            d = ImageDraw.Draw(ui); d.rectangle([196, 84, 256, 108], fill=(20, 18, 42, 235)); d.rectangle([196, 84, 256, 108], outline=(255, 255, 255))
            text(ui, 204, 88, f"D-{max(1, int(20 - k * 19)):02d}", (125, 255, 138), shadow=False)
            dialog(ui, "배 속에서 산소와 영양을", "직접 챙겨 주면서요", t, 12.2)
    else:
        k = t - 16
        put(bg, spr(bulge=round(max(.95, 1.25 - k * .2), 2), eye="wow" if k < 1.5 else "happy", scale=1.15), 80, 118)
        for i in range(11):
            p = min(1.0, max(0, (k - i * .14) * .75))
            if p <= 0: continue
            a = math.radians(140 + (i * 37) % 110); dd = 12 + p * 56
            put(bg, spr(BABY, BABYB, scale=.34), 86 + math.cos(a) * dd, 132 + math.sin(a) * dd * .9 - p * 14)
        if k < 1.2: burst(bg, 88, 134, int(k * 5) % 3)
        def ex(ui, k=k):
            if k > .3: text(ui, 26, 96, "뿅!", (255, 90, 138), size=2)
            if k > 2.4:
                d = ImageDraw.Draw(ui); d.rectangle([150, 300, 256, 330], fill=(255, 225, 77)); d.rectangle([150, 300, 256, 330], outline=(20, 18, 42))
                text(ui, 203, 307, "상식 완료!", (20, 18, 42), center=True, shadow=False)
            dialog(ui, "때가 되면 아빠가", "새끼를 직접 낳아요!", t, 16.2)
    img = eight(bg) if bits == 8 else bg.resize((AW * AS, AH * AS), Image.NEAREST)
    img.alpha_composite(ui_layer(t, ex).resize((UW * US, UH * US), Image.NEAREST))
    return img.convert("RGB")

if __name__ == "__main__":
    out = sys.argv[1]
    if len(sys.argv) > 2:
        for s in (2.0, 6.0, 10.0, 14.0, 18.6): frame(s).save(f"{out}_{s}.png")
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out + ".part.mp4"], stdin=subprocess.PIPE)
    last = im = None
    for i in range(int(DUR * FPS)):
        key = int(i / FPS / STEP)
        if key != last: im = frame(i / FPS).tobytes(); last = key
        p.stdin.write(im)
    p.stdin.close(); p.wait(); os.replace(out + ".part.mp4", out)
