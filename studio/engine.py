"""오늘 상식 완료 — SVG 모션그래픽 렌더 엔진.
각 프레임을 SVG로 만들고 rsvg-convert로 래스터화해 ffmpeg로 인코딩한다."""
import math, subprocess, sys, os, random, re
from multiprocessing import Pool
from PIL import ImageFont

W, H, FPS = 1080, 1920, 30
FONT = "Noto Sans CJK KR"
_meas = {}

def measure(text, size, weight="bold"):
    key = (size, weight)
    if key not in _meas:
        f = "/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc" % ("Black" if weight == "black" else "Bold")
        _meas[key] = ImageFont.truetype(f, size, index=1)
    return _meas[key].getlength(text)

# ---------- easing ----------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def prog(t, a, b): return clamp((t - a) / (b - a)) if b > a else (1.0 if t >= a else 0.0)
def eo(x): x = clamp(x); return 1 - (1 - x) ** 3            # ease-out cubic
def eio(x): x = clamp(x); return 3 * x * x - 2 * x * x * x  # smoothstep
def back(x, s=1.6): x = clamp(x); x -= 1; return x * x * ((s + 1) * x + s) + 1
def lerp(a, b, x): return a + (b - a) * x
def mix(c1, c2, x):
    a = [int(c1[i:i + 2], 16) for i in (1, 3, 5)]; b = [int(c2[i:i + 2], 16) for i in (1, 3, 5)]
    return "#%02x%02x%02x" % tuple(round(lerp(a[i], b[i], clamp(x))) for i in range(3))

def esc(s): return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

ACC2 = "#f2b84b"
def rich(text, accent):
    """'**강조**' → accent, '~~강조~~' → 보조색(ACC2)."""
    out, pos = [], 0
    for m in re.finditer(r"\*\*(.+?)\*\*|~~(.+?)~~", text):
        out.append(esc(text[pos:m.start()]))
        out.append(f'<tspan fill="{accent if m.group(1) else ACC2}">{esc(m.group(1) or m.group(2))}</tspan>')
        pos = m.end()
    out.append(esc(text[pos:]))
    return "".join(out)

def plain(text): return text.replace("**", "").replace("~~", "")

def txt(x, y, s, size, fill="#fff", weight=700, anchor="middle", op=1.0, extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-weight="{weight}" font-size="{size}" '
            f'fill="{fill}" text-anchor="{anchor}" opacity="{op:.3f}" {extra}>{s}</text>')

# ---------- video ----------
class Video:
    def __init__(self, name, title_lines, accent, bg=("#1a2130", "#07090d"), tag="오늘 상식 완료"):
        self.name, self.title_lines, self.accent, self.bg, self.tag = name, title_lines, accent, bg, tag
        self.scenes, self.caps = [], []
        self.warp = None  # [(new_a, new_b, old_a, old_b)]
        self.hook_art = None  # 썸네일 A 그림(SVG 조각, 1080x1920). 있으면 첫 1초는 이 그림으로 시작

    def scene(self, dur, fn): self.scenes.append((dur, fn))
    def cap(self, a, b, text): self.caps.append((a, b, text))

    @property
    def duration(self): return sum(d for d, _ in self.scenes)

    @property
    def out_duration(self): return self.warp[-1][1] if self.warp else self.duration

    def old_t(self, T):
        if not self.warp: return T
        for na, nb, oa, ob in self.warp:
            if T < nb: return oa + (ob - oa) * max(0.0, T - na) / (nb - na)
        return self.warp[-1][3] - 1e-6

    def defs(self):
        a, b = self.bg
        return (f'<defs><radialGradient id="bg" cx=".5" cy=".42" r=".75"><stop offset="0" stop-color="{a}"/>'
                f'<stop offset="1" stop-color="{b}"/></radialGradient>'
                '<filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="18"/></filter>'
                '<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6"/></filter>'
                '<linearGradient id="vign" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity=".55"/>'
                '<stop offset=".22" stop-color="#000" stop-opacity="0"/><stop offset=".78" stop-color="#000" stop-opacity="0"/>'
                '<stop offset="1" stop-color="#000" stop-opacity=".6"/></linearGradient></defs>')

    HOOK = 1.0   # 첫 1초: 제목이 화면 가운데 크게 → 위로 올라가 자리 잡음 (피드 첫인상 = 썸네일)

    def title_size(self, base):
        size = base
        while max(measure(plain(l), size, "black") for l in self.title_lines) > 980 and size > 56: size -= 2
        return size

    def header(self, T):
        out = []
        # 제목: 0~0.55s 가운데 크게, 0.55~1.0s 위로 이동하며 작아짐
        k = 1.0 if self.hook_art else eio(prog(T, self.HOOK * 0.55, self.HOOK))
        big, small = self.title_size(118), self.title_size(84)
        size = lerp(big, small, k)
        lh = size * 1.22
        n = len(self.title_lines)
        y0 = lerp(880 - lh * (n - 1) / 2, 318, k)
        pop = 1.0 if self.hook_art else (back(prog(T, 0.0, 0.3)) if T < 0.3 else 1.0)
        scale = lerp(0.82, 1.0, pop)
        if k < 1:   # 가운데 제목 뒤 어둡게
            out.append(f'<rect width="{W}" height="{H}" fill="#000" fill-opacity="{0.55 * (1 - k):.3f}"/>')
        t_op = eio(prog(T, self.HOOK * 0.55, self.HOOK)) if self.hook_art else 1.0   # 썸네일 그림 위에 제목이 겹치지 않게
        out.append(f'<g opacity="{t_op:.3f}" transform="translate(540 {y0:.1f}) scale({scale:.3f}) translate(-540 {-y0:.1f})">')
        for i, line in enumerate(self.title_lines):
            out.append(txt(540, y0 + i * lh, rich(line, self.accent), round(size), weight=900,
                           extra='stroke="#05070b" stroke-width="10" stroke-linejoin="round" paint-order="stroke"'))
        out.append('</g>')
        tag_op = prog(T, self.HOOK * 0.7, self.HOOK)
        out.append(f'<g opacity="{tag_op:.3f}"><rect x="{540 - 110}" y="186" width="220" height="40" rx="20" fill="{self.accent}" fill-opacity=".16"/>')
        out.append(txt(540, 214, esc(self.tag), 22, fill=self.accent, weight=700) + '</g>')
        # 진행 바
        p = T / self.duration
        out.append(f'<rect x="80" y="150" width="920" height="5" rx="2.5" fill="#fff" fill-opacity=".12"/>')
        out.append(f'<rect x="80" y="150" width="{920 * p:.1f}" height="5" rx="2.5" fill="{self.accent}"/>')
        return "".join(out)

    def caption(self, T):
        for a, b, text in self.caps:
            if a <= T < b:
                inn = eo(prog(T, a, a + 0.22)); out = 1 - prog(T, b - 0.15, b)
                op = min(inn, out)
                if self.hook_art: op *= eio(prog(T, self.HOOK * 0.55, self.HOOK))
                lines = text.split("\n")
                size = 58
                while max(measure(plain(l), size) for l in lines) > 900 and size > 44: size -= 2
                lh = round(size * 1.42)
                widths = [measure(plain(l), size) for l in lines]
                bw = max(widths) + 72; bh = lh * len(lines) + 40
                cy = 1340; top = cy - bh / 2
                dy = (1 - inn) * 18
                s = [f'<g opacity="{op:.3f}" transform="translate(0 {dy:.1f})">',
                     f'<rect x="{540 - bw / 2:.1f}" y="{top:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="26" fill="#000" fill-opacity=".52"/>']
                for i, l in enumerate(lines):
                    s.append(txt(540, top + 20 + lh * i + lh * 0.74, rich(l, self.accent), size, weight=700))
                s.append('</g>')
                return "".join(s)
        return ""

    def frame_svg(self, i):
        T = self.old_t(i / FPS)
        acc, start = 0.0, 0.0
        body = ""
        for k, (d, fn) in enumerate(self.scenes):
            if T < acc + d or k == len(self.scenes) - 1:
                t = T - acc
                fade = eo(prog(t, 0, 0.28)) if k > 0 else 1.0
                fade *= 1 - prog(t, d - 0.18, d) if k < len(self.scenes) - 1 else 1.0
                if k == 0 and not self.hook_art: fade *= lerp(0.35, 1.0, eio(prog(T, self.HOOK * 0.55, self.HOOK)))
                body = f'<g opacity="{fade:.3f}">{fn(t, d)}</g>'
                break
            acc += d
        if self.hook_art and T < self.HOOK:
            body += f'<g opacity="{1 - eio(prog(T, self.HOOK * 0.6, self.HOOK)):.3f}">{self.hook_art}</g>'
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{self.defs()}'
                f'<rect width="{W}" height="{H}" fill="url(#bg)"/>{body}'
                f'<rect width="{W}" height="{H}" fill="url(#vign)"/>{self.header(T)}{self.caption(T)}</svg>')

def image_art(path):
    """사진/AI 그림 파일을 1080x1920 화면에 꽉 채우는 SVG 조각(hook_art용)."""
    import base64
    ext = "png" if path.lower().endswith(".png") else "jpeg"
    data = base64.b64encode(open(path, "rb").read()).decode()
    return (f'<image href="data:image/{ext};base64,{data}" x="0" y="0" width="{W}" height="{H}" '
            'preserveAspectRatio="xMidYMid slice"/>')

def _raster(svg):
    return subprocess.run(["rsvg-convert", "-f", "png"], input=svg.encode(), capture_output=True, check=True).stdout

def still(video, seconds, path):
    i = int(seconds * FPS)
    open(path, "wb").write(_raster(video.frame_svg(i)))

_V = None
def _init(v):
    global _V; _V = v
def _job(i): return _raster(_V.frame_svg(i))

def render(video, out):
    n = int(round(video.out_duration * FPS))
    tmp = out[:-4] + ".part.mp4"
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "png",
                           "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                           "-movflags", "+faststart", "-r", str(FPS), tmp], stdin=subprocess.PIPE)
    with Pool(2, initializer=_init, initargs=(video,)) as pool:
        for k, png in enumerate(pool.imap(_job, range(n), chunksize=4)):
            ff.stdin.write(png)
            if k % 150 == 0: print(f"{video.name}: {k}/{n}", flush=True)
    ff.stdin.close()
    if ff.wait() == 0: os.replace(tmp, out)
    else: sys.exit("ffmpeg failed")
