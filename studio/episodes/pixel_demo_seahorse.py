"""픽셀그래픽 시연 영상(무음, 약 20초): 해마 아빠 출산. 그림은 12fps로 끊어 움직여 게임 느낌, 자막은 타자기처럼 한 글자씩."""
import sys, os, math, random, subprocess
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pixel import Canvas, INK, W, H
FPS, STEP = 30, 1 / 12
rnd = random.Random(7)
BUB = [(rnd.randrange(8, 208), rnd.randrange(60, 300), rnd.uniform(6, 14)) for _ in range(18)]
KELP = [(14, 0), (30, 1.5), (186, .7), (202, 2.2)]

def sea(c, t):
    c.fill([(0, "#6fe3f0"), (40, "#55d0e6"), (90, "#3fb8da"), (150, "#2c9ccb"), (210, "#1f82b8"), (260, "#176aa0")])
    for x in (30, 92, 150):  # 계단 빛줄기
        for k in range(30):
            y = k * 9
            if y < 260: c.px[y:y + 9, x + k * 2:x + k * 2 + 14] = (c.px[y:y + 9, x + k * 2:x + k * 2 + 14] * 0.85 + 255 * 0.15).astype("uint8")
    for x, ph in KELP:
        sway = int(3 * math.sin(t * 2 + ph))
        c.line([(x, 300), (x + sway // 2, 260), (x + sway, 215), (x + sway // 2, 180)], "#2e9a6a", width=5)
    c.rect(0, 290, 216, 94, "#e8c98e", shading=False)
    for x in range(0, 216, 12): c.px[290 + (x // 12 % 2), x:x + 6] = (201, 165, 106)
    for bx, by, sp in BUB:
        y = int((by - t * sp * 3) % 280) + 10
        c.px[y, bx:bx + 3] = (230, 250, 255); c.px[y + 1:y + 3, bx - 1] = (230, 250, 255); c.px[y + 1:y + 3, bx + 3] = (230, 250, 255); c.px[y + 3, bx:bx + 3] = (230, 250, 255)

def horse(c, x, y, col="#ff9a3c", belly="#ffe2b8", face=1, s=1.0, mood="calm", bulge=1.0):
    """face=1 오른쪽, -1 왼쪽을 봄."""
    S = lambda v: int(round(v * s)); f = face
    X = lambda v: x + f * S(v)
    c.line([(X(-4), y + S(38)), (X(-10), y + S(58)), (X(-2), y + S(70)), (X(8), y + S(66)), (X(6), y + S(58)), (X(0), y + S(60))], col, width=max(2, S(6)))
    c.ellipse(x, y + S(14), S(20), S(30), col)
    c.ellipse(X(7), y + S(22), S(12 * bulge), S(15 * bulge), belly, shading=False)
    c.poly([(X(-18), y + S(4)), (X(-30), y - S(2)), (X(-28), y + S(16)), (X(-18), y + S(16))], "#ffd08a")
    c.poly([(X(6), y - S(26)), (X(34), y - S(24)), (X(34), y - S(18)), (X(6), y - S(14))], col)
    c.ellipse(x, y - S(22), S(15), S(12), col)
    c.poly([(X(-2), y - S(33)), (X(-6), y - S(43)), (X(-10), y - S(32))], col)
    if s >= .6:
        ex, ey = X(4) - (1 if f < 0 else 0) * S(4), y - S(27)
        if mood == "happy":
            c.px[ey + 2, ex:ex + S(5)] = INK; c.px[ey + 1, ex + 1:ex + S(4)] = INK
        elif mood == "wow":
            c.rect(ex - 1, ey - 1, S(6), S(6), "#ffffff", outline=False, shading=False); c.px[ey + 1:ey + 3, ex + 1:ex + 3] = INK
        else:
            c.rect(ex, ey, S(4), S(4), "#ffffff", outline=False, shading=False); c.px[ey + 1:ey + 3, ex + 1:ex + 3] = INK
        c.px[y - S(17):y - S(15), X(2) if f > 0 else X(7):(X(2) if f > 0 else X(7)) + S(5)] = (255, 122, 154)

def heart(c, x, y, col="#ff5a8a"):
    for dy, row in enumerate([".XX.XX.", "XXXXXXX", "XXXXXXX", ".XXXXX.", "..XXX..", "...X..."]):
        for dx, ch in enumerate(row):
            if ch == "X": c.px[y + dy, x + dx] = tuple(int(col[i:i + 2], 16) for i in (1, 3, 5))

def dialog(c, text1, text2, t, t0, hl="#ffe14d"):
    c.rect(8, 304, 200, 54, "#14122a", shading=False)
    for (a, b) in [((305, 9), (305, 207)), ((357, 9), (357, 207))]: c.px[a[0], a[1]:b[1]] = (255, 255, 255)
    c.px[305:358, 9] = (255, 255, 255); c.px[305:358, 206] = (255, 255, 255)
    n = int((t - t0) * 14)  # 초당 14글자 타자기
    s1 = text1[:max(0, n)]; s2 = text2[:max(0, n - len(text1))]
    if s1: c.text(108 - c_len(text1) // 2, 312, s1, "#ffffff", outline=False)
    if s2: c.text(108 - c_len(text2) // 2, 332, s2, hl, outline=False)
    if n > len(text1) + len(text2) and int(t * 3) % 2: c.text(195, 342, "▼", "#ffffff", outline=False)

from PIL import ImageFont
_F = ImageFont.truetype("/usr/share/fonts/opentype/unifont/unifont.otf", 16)
def c_len(s): return int(_F.getlength(s))

def title(c, t):
    c.text(108, 12, "오늘 상식 완료", "#14122a", center=True, outline=False)
    c.text(108, 34, "새끼를 낳는 건", "#ffffff", center=True)
    c.text(108, 54, "아빠 해마?", "#ffe14d", size=2, center=True)

def burst(c, x, y, k):
    for a in range(0, 360, 45):
        r0, r1 = 8 + k * 6, 14 + k * 8
        c.line([(x + int(r0 * math.cos(math.radians(a))), y + int(r0 * math.sin(math.radians(a)))),
                (x + int(r1 * math.cos(math.radians(a))), y + int(r1 * math.sin(math.radians(a))))], "#ffffff", width=2, shading=False)

def frame(T):
    t = int(T / STEP) * STEP     # 12fps로 끊기
    bob = 2 if int(t * 4) % 2 else 0
    c = Canvas(); sea(c, t)
    if t < 4:      # 1. 아빠 소개
        horse(c, 108, 170 + bob, s=1.6)
        dialog(c, "바다 숲의 아빠 해마,", "배가 유난히 볼록하죠?", t, 0.4)
    elif t < 8:    # 2. 짝짓기 춤
        k = t - 4; sp = int(4 * math.sin(k * 5))
        horse(c, 66, 180 + sp, "#ff8fb1", "#ffd6e4", face=1, s=1.1, mood="happy")
        horse(c, 150, 180 - sp, s=1.1, face=-1, mood="happy")
        if int(k * 3) % 2: heart(c, 104, 120 + int(-k * 4))
        dialog(c, "짝짓기 춤을 추던 엄마가", "알을 아빠 배에 쏙!", t, 4.2)
    elif t < 12:   # 3. 알 전달
        k = (t - 8) / 4
        horse(c, 60, 180, "#ff8fb1", "#ffd6e4", face=1, s=1.1)
        horse(c, 152, 180, s=1.1, face=-1, bulge=1.0 + .35 * k)
        for i in range(8):
            p = min(1, max(0, k * 1.6 - i * .08))
            ex = int(78 + (138 - 78) * p) + (i % 3) * 3; ey = int(208 + math.sin(p * math.pi) * -18) + (i // 3) * 3
            if p < 1: c.rect(ex, ey, 3, 3, "#ffb547", shading=False)
        dialog(c, "알 수백 개를 넘겨받은", "아빠가 2~4주 품어요", t, 8.2)
    elif t < 16:   # 4. 품기(배 커짐)
        k = (t - 12) / 4
        horse(c, 108, 170 + bob, s=1.6, bulge=1.3 + .15 * math.sin(t * 6))
        c.rect(150, 96, 56, 22, "#14122a", shading=False); c.text(155, 99, f"D-{max(1, int(20 - k * 19))}", "#7dff8a", outline=False)
        dialog(c, "배 속에서 산소와 영양을", "직접 챙겨 주면서요", t, 12.2)
    else:          # 5. 출산
        k = t - 16
        horse(c, 132, 170, s=1.5, mood="wow" if k < 1.5 else "happy", bulge=max(.9, 1.3 - k * .3))
        for i in range(10):
            p = min(1.0, max(0, (k - i * .15) * .7))
            if p <= 0: continue
            a = math.radians(140 + (i * 37) % 110); d = 24 + p * 80
            horse(c, int(130 + math.cos(a) * d), int(196 + math.sin(a) * d * .9) - int(p * 20), "#ffcf7a", "#fff0c8", face=1, s=.45)
        if k < 1.2: burst(c, 128, 200, int(k * 5) % 3)
        if k > .3: c.text(40, 90, "뿅!", "#ff5a8a", size=2)
        if k > 2.4:
            c.rect(46, 238, 124, 30, "#ffe14d", shading=False); c.text(108, 245, "상식 완료!", "#14122a", center=True, outline=False)
        dialog(c, "때가 되면 아빠가", "새끼를 직접 낳아요!", t, 16.2)
    title(c, t)
    return c.to_image()

if __name__ == "__main__":
    out = sys.argv[1]; dur = 20.0
    if len(sys.argv) > 2:
        for s in (2.0, 6.0, 10.0, 14.0, 18.5): frame(s).save(f"{out}_{s}.png")
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1080x1920", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out + ".part.mp4"], stdin=subprocess.PIPE)
    last, im = None, None
    for i in range(int(dur * FPS)):
        T = i / FPS; key = int(T / STEP)
        if key != last: im = frame(T).tobytes(); last = key
        p.stdin.write(im)
    p.stdin.close(); p.wait(); os.replace(out + ".part.mp4", out)
