"""8비트 테스트: 목욕하면 손가락이 쭈글쭈글해지는 이유 (무음, 16초)."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pixel8 import Art, UI, compose, render, P

def bath(a):
    a.band([(0, "lcyan"), (90, "w")])
    for y in range(0, 90, 10):
        for x in range(0, 72, 10): a.px[y, x:x + 10] = P["g"]; a.px[y:y + 10, x] = P["g"]
    a.rect(0, 92, 72, 36, "w", "g"); a.px[92:94, :] = P["lcyan"]

def hand(a, x, y, wr=0.0, grip=False):
    # 손바닥 + 손가락 4개 + 엄지 (주름 wr 0~1)
    a.rect(x, y, 26, 20, "skin", "skind")
    for i, (dx, L) in enumerate([(0, 18), (7, 21), (14, 20), (21, 16)]):
        a.rect(x + dx, y - L + 2, 6, L, "skin", "skind")
        for k in range(int(wr * 4)):
            yy = y - L + 4 + k * 2
            a.dot(x + dx + 1, yy, "skind"); a.dot(x + dx + 3, yy, "skind"); a.dot(x + dx + 2, yy + 1, "skind"); a.dot(x + dx + 4, yy + 1, "skind")
    a.poly([(x + 26, y + 8), (x + 33, y - 2), (x + 35, y + 1), (x + 28, y + 14)], "skin", "skind")

def frame(t):
    a, u = Art(), UI(); bath(a); bob = int(t * 3) % 2
    u.title("목욕하면 손가락", "왜 쭈글?")
    if t < 4:                              # 1. 쭈글해지는 손
        hand(a, 22, 66 + bob, wr=min(1, t / 3))
        for k in range(3): a.dot(18 + k * 14, 96 + (int(t * 4 + k) % 3), "blue")
        u.dialog("목욕하고 나면 손끝이", "쭈글쭈글해지죠?", t, .3)
    elif t < 8:                            # 2. 물 탓? X
        k = t - 4; hand(a, 22, 66, wr=1)
        if k > 1:
            a.line([(8, 24), (20, 36)], "red", 2); a.line([(20, 24), (8, 36)], "red", 2)
        u.dialog("물을 먹어 불은 게", "아니에요!", t, 4.2, hl=(248, 120, 88))
        if k > 1: u.text(84, 100, "물 탓?", (248, 56, 0), size=2)
    elif t < 12:                           # 3. 신경 신호 → 혈관 수축
        k = t - 8; hand(a, 22, 66, wr=1)
        a.rect(30, 86, 10, 30, "skin", "skind")  # 팔
        seg = int(k * 6) % 8
        pts = [(35, 116), (33, 108), (37, 100), (33, 92), (37, 84), (33, 76), (37, 68), (34, 58)]
        a.line(pts[:2 + seg], "gold", 1)
        if int(k * 4) % 2: a.ell(*pts[min(1 + seg, 7)], 2, 2, "yel")
        u.dialog("신경이 손끝 혈관을 조여서", "살이 쪼그라든 거예요", t, 8.2)
        u.stamp(205, 130, "신경 ON!")
    else:                                  # 4. 미끄럼 방지(가설)
        k = t - 12; hand(a, 16, 66, wr=1)
        bx = 48 + int(2 * math.sin(k * 6)); a.ell(bx + 6, 52, 6, 6, "cyan", "blue"); a.dot(bx + 4, 49, "w")
        for i in range(3): a.dot(bx + 13, 58 + i * 3 - int(k * 4) % 3, "blue")
        u.dialog("젖은 걸 덜 미끄럽게 잡으려는", "적응이라는 가설도 있어요", t, 12.2)
        if k > 2.3: u.stamp(70, 300, "상식 완료!")
    return compose(a, u)

if __name__ == "__main__":
    out = sys.argv[1]
    if len(sys.argv) > 2:
        for s in (3.0, 6.0, 10.0, 15.0): frame(s).save(f"{out}_{s}.png")
    else: render(frame, 16.0, out)
