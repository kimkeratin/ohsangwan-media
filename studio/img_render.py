"""그림(챗지피티 픽셀아트 등) 장면 → 쇼츠 무음 영상. v2 형식 그대로:
문장마다 그림 1장, 컷 2개(넓게 → 주인공 쪽으로 당겨서), 컷마다 느린 줌, 처음 2.6초 큰 질문, 외곽선 한 줄 자막,
떨어지는 눈(선택), 마지막 문장 뒷부분 댓글 질문, 첫 0.6초는 썸네일.
사용: from img_render import Ep; ep = Ep(...); ep.render(out) → {"video_seconds", "voiceover", "cuts"}"""
import json, math, random, subprocess, re
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
FONT = "/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc"
YEL = (255, 210, 63)
LEAD, TAIL = 0.2, 0.6


def load(path):
    im = Image.open(path).convert("RGB")
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x0 = (im.width - W) // 2; y0 = (im.height - H) // 2
    return np.array(im.crop((x0, y0, x0 + W, y0 + H)))


def font(size): return ImageFont.truetype(FONT, size, index=1)


def rich_line(draw, text, cx, y, size, stroke=14, base=(255, 255, 255)):
    """'**강조**'는 노란색. 가운데 정렬, 960px 넘으면 줄인다."""
    parts = []
    for i, seg in enumerate(re.split(r"\*\*", text)):
        if seg: parts.append((seg, YEL if i % 2 else base))
    f = font(size)
    total = sum(draw.textlength(s, font=f) for s, _ in parts)
    while total > 960 and size > 40:
        size -= 2; f = font(size); total = sum(draw.textlength(s, font=f) for s, _ in parts)
    x = cx - total / 2
    for s, c in parts:
        draw.text((x, y), s, font=f, fill=c, stroke_width=stroke, stroke_fill=(0, 0, 0))
        x += draw.textlength(s, font=f)


class Ep:
    def __init__(self, images, caps, timings, cams, title, end_q=None, hook_img=None, overlays=None, snow=True, seed=1, pixel=False):
        self.interp = cv2.INTER_NEAREST if pixel else cv2.INTER_LINEAR
        self.imgs = [load(p) for p in images]
        self.caps, self.T, self.cams = caps, timings, cams
        self.title, self.end_q = title, end_q
        self.hook = load(hook_img) if hook_img else None
        self.overlays = overlays or {}
        base = timings[0][0]
        st = [0.0] + [LEAD + t[0] - base for t in timings[1:]]
        self.win = [(st[i], st[i + 1] if i + 1 < len(st) else LEAD + timings[-1][0] + timings[-1][1] - base + TAIL) for i in range(len(st))]
        self.dur = self.win[-1][1]
        r = random.Random(seed)
        self.flakes = [(r.uniform(0, W), r.uniform(0, H), r.choice([12, 12, 24]) if pixel else r.choice([6, 6, 12]), r.uniform(60, 140), r.uniform(0, 6)) for _ in range(70)] if snow else []
        self._cache = {}

    def cuts(self):
        out = []
        for a, b in self.win:
            out += [a, (a + b) / 2]
        return [round(c, 2) for c in out[1:]]

    def frame_scene(self, k, t):
        a, b = self.win[k]; mid = (a + b) / 2
        shot = 0 if t < mid else 1
        z, fx, fy = self.cams[k][shot]
        u = (t - (a if shot == 0 else mid)) / max(1e-3, (mid - a) if shot == 0 else (b - mid))
        z = z * (1.0 + 0.07 * (3 * u * u - 2 * u ** 3))
        w, h = W / z, H / z
        x0 = min(max(fx - w / 2, 0), W - w); y0 = min(max(fy - h / 2, 0), H - h)
        M = np.float32([[z, 0, -x0 * z], [0, z, -y0 * z]])
        return cv2.warpAffine(self.imgs[k], M, (W, H), flags=self.interp, borderMode=cv2.BORDER_REFLECT), (z, x0, y0)

    def text_layer(self, T, k):
        key = None
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
        # 자막 띠
        a, b = self.win[k]
        lines = self.caps[k].split("\n")
        wts = [max(1, len(l.replace("**", ""))) for l in lines]
        acc = a; line = lines[-1]
        for l, n in zip(lines, wts):
            e = acc + (b - a) * n / sum(wts)
            if T < e: line = l; break
            acc = e
        if T >= 0.6:
            rich_line(d, line, W / 2, 1400, 66)
        if 0.6 <= T < 2.6:
            for i, l in enumerate(self.title):
                rich_line(d, l, W / 2, 300 + i * 140, 112, stroke=16)
        if self.end_q and k == len(self.win) - 1 and T >= (a + b) / 2:
            rich_line(d, self.end_q[0], W / 2, 300, 72)
            rich_line(d, self.end_q[1], W / 2, 400, 60, base=YEL)
        return layer

    def frame(self, i):
        T = i / FPS
        k = next(j for j, (a, b) in enumerate(self.win) if T < b or j == len(self.win) - 1)
        img, cam = self.frame_scene(k, T)
        a, b = self.win[k]
        if k > 0 and T - a < 0.15:   # 짧은 디졸브
            prev, _ = self.frame_scene(k - 1, a - 1e-3)
            f = (T - a) / 0.15
            img = (prev * (1 - f) + img * f).astype(np.uint8)
        if self.hook is not None and T < 0.9:
            f = 1.0 if T < 0.6 else 1 - (T - 0.6) / 0.3
            img = (self.hook * f + img * (1 - f)).astype(np.uint8)
        pil = Image.fromarray(img).convert("RGBA")
        if k in self.overlays and T >= 0.6:
            pil = Image.alpha_composite(pil, self.overlays[k](T - a, b - a, cam))
        # 눈(블록 입자)
        if self.flakes:
            sn = Image.new("RGBA", (W, H), (0, 0, 0, 0)); sd = ImageDraw.Draw(sn)
            for (x, y, s, sp, ph) in self.flakes:
                xx = (x + 20 * math.sin(T * 0.8 + ph)) % W; yy = (y + sp * T) % H
                g = 12 if self.interp == cv2.INTER_NEAREST else 6; xx -= xx % g; yy -= yy % g
                sd.rectangle([xx, yy, xx + s - 1, yy + s - 1], fill=(255, 255, 255, 200 if s in (6, 12) else 140))
            pil = Image.alpha_composite(pil, sn)
        # 자막 뒤 어둡게
        band = np.zeros((H, W, 4), np.uint8)
        for y in range(1340, 1560):
            al = 150 * min(1, (y - 1340) / 50, (1560 - y) / 50)
            band[y, :, 3] = int(al)
        pil = Image.alpha_composite(pil, Image.fromarray(band, "RGBA"))
        pil = Image.alpha_composite(pil, self.text_layer(T, k))
        return np.array(pil.convert("RGB"))

    def still(self, T, path):
        Image.fromarray(self.frame(int(T * FPS))).save(path)

    def render(self, out):
        n = int(round(self.dur * FPS))
        ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                               "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out],
                              stdin=subprocess.PIPE)
        for i in range(n):
            ff.stdin.write(self.frame(i).tobytes())
            if i % 150 == 0: print(f"{i}/{n}", flush=True)
        ff.stdin.close(); ff.wait()
        base = self.T[0][0]
        return {"video_seconds": round(self.dur, 2),
                "voiceover": {"startAtSeconds": LEAD, "trimStartSeconds": round(base, 3), "durationSeconds": round(self.T[-1][0] + self.T[-1][1] - base, 3)},
                "cuts": self.cuts()}
