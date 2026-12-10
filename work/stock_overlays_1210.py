"""v3 합성용: 실사(Pexels) 구간의 자막·훅·댓글 질문 오버레이 계산 (엔진 caption_v2와 같은 비례 분할)."""
import json, re, sys
sys.path.insert(0, "studio/episodes"); sys.path.insert(0, "studio")
plain = lambda s: re.sub(r"\*\*|~~", "", s)
LEAD = 0.2
def starts(T, end):
    b = T[0][0]; st = [0.0] + [LEAD + t[0] - b for t in T[1:]]
    return [(st[i], st[i + 1] if i + 1 < len(st) else end) for i in range(len(st))]
def chunks(text, a, b):
    ls = text.split("\n"); w = [max(1, len(plain(l))) for l in ls]; acc = a; out = []
    for l, n in zip(ls, w):
        e = acc + (b - a) * n / sum(w); out.append((acc, e, l)); acc = e
    return out
CAP = {"x": 0.03, "y": 0.715, "width": 0.94, "height": 0.08}
def cap_ov(t0, t1, l):
    hi = "**" in l or "~~" in l
    return {"kind": "text", "text": plain(l).strip(), "start": round(t0, 2), "duration": round(t1 - t0, 2), "position": CAP,
            "style": {"fontSize": 64, "fontWeight": 900, "color": "#ffd23f" if hi else "#ffffff", "strokeColor": "#000000", "strokeWidth": 12, "textAlign": "center"}}
def top(t0, t1, text, y, size, color):
    return {"kind": "text", "text": text, "start": round(t0, 2), "duration": round(t1 - t0, 2), "position": {"x": 0.03, "y": y, "width": 0.94, "height": 0.08},
            "style": {"fontSize": size, "fontWeight": 900, "color": color, "strokeColor": "#000000", "strokeWidth": 14, "textAlign": "center"}}
def credit(t0, t1, who):
    return {"kind": "text", "text": f"영상: Pexels ({who})", "start": round(t0, 2), "duration": round(t1 - t0, 2),
            "position": {"x": 0.25, "y": 0.955, "width": 0.5, "height": 0.025}, "style": {"fontSize": 22, "fontWeight": 500, "color": "#dddddd", "strokeWidth": 0}}
def build(caps, sents, stock_spans):
    ov = []
    for a, b in stock_spans:
        for k, (sa, sb) in enumerate(sents):
            for c0, c1, l in chunks(caps[k], sa, sb):
                lo, hi = max(a, c0), min(b, c1)
                if hi - lo > 0.05: ov.append(cap_ov(lo, hi, l))
    return ov
out = {}
import baby_heart as B, light_pillar as L
TB = json.load(open("work/t_baby.json")); TL = json.load(open("work/t_pillar.json"))
sb = starts(TB, 42.28); sl = starts(TL, 43.59)
ob = build(B.CAPS, sb, [(0.9, sb[0][1]), (39.72, 42.28)])
ob += [top(0.9, 2.6, "아기 심장은", 0.15, 104, "#ffffff"), top(0.9, 2.6, "첫 숨에 바뀐다", 0.22, 104, "#ffd23f"),
       top(39.8, 42.28, "여러분은 4명 중 1명일까요?", 0.17, 72, "#ffffff"), top(39.8, 42.28, "댓글로 알려 주세요", 0.235, 60, "#ffd23f"),
       credit(0.9, sb[0][1], "James Cheney"), credit(39.72, 42.28, "James Cheney")]
ol = build(L.CAPS, sl, [sl[1], sl[3], sl[9]])
ol += [top(sl[9][0] + 0.2, 43.59, "빛기둥, 직접 본 적 있나요?", 0.17, 72, "#ffffff"), top(sl[9][0] + 0.2, 43.59, "댓글로 알려 주세요", 0.235, 60, "#ffd23f"),
       credit(*sl[1], "binary Ego"), credit(*sl[3], "Nikita Nikitin"), credit(sl[9][0], 43.59, "Luca Dross")]
json.dump({"baby": {"sents": sb, "overlays": ob}, "pillar": {"sents": sl, "overlays": ol}}, open("work/overlays_1210.json", "w"), ensure_ascii=False, indent=1)
print(json.dumps(sb)); print(json.dumps(sl)); print(len(ob), len(ol))
