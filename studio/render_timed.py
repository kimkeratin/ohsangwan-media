"""vidIQ 내레이션 줄별 길이에 맞춰 무음 영상을 렌더한다.
사용: python3 studio/render_timed.py studio/episodes/<모듈>.py timings.json out.mp4
timings.json = [[startSeconds, durationSeconds], ...]  (이 영상 대사만, vidIQ voiceover 결과 lines 값 그대로)
캡션 k개 = 대사 k줄. 각 캡션 구간은 다음 대사 시작까지 늘어나고, 영상 앞에 LEAD초, 끝에 TAIL초를 둔다.
compose 할 때 voiceover.startAtSeconds = LEAD, trimStartSeconds = 첫 줄 start, durationSeconds = 마지막 줄 끝 - 첫 줄 start.
"""
import sys, json, importlib.util, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engine import render
LEAD, TAIL = 0.2, 0.6
path, tj, out = sys.argv[1:4]
spec = importlib.util.spec_from_file_location("ep", path); mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
v = mod.v
caps = sorted(v.caps)
T = json.load(open(tj))
assert len(T) == len(caps), f"대사 {len(T)}줄 / 캡션 {len(caps)}개 불일치"
base = T[0][0]
warp = []
for k, (a, b, _) in enumerate(caps):
    oa = 0.0 if k == 0 else a
    ob = caps[k + 1][0] if k + 1 < len(caps) else v.duration
    na = 0.0 if k == 0 else LEAD + (T[k][0] - base)
    nb = LEAD + (T[k + 1][0] - base) if k + 1 < len(T) else LEAD + (T[k][0] + T[k][1] - base) + TAIL
    warp.append((na, nb, oa, ob))
v.warp = warp
if len(sys.argv) > 4 and sys.argv[4] == '--dry': pass
else: render(v, out)
res = {"video_seconds": round(warp[-1][1], 2), "voiceover": {"startAtSeconds": LEAD, "trimStartSeconds": round(base, 3), "durationSeconds": round(T[-1][0] + T[-1][1] - base, 3)}}
if getattr(v, "v2", False):
    res["cuts"] = [round(v.new_t(c), 2) for c in v.cut_times()]   # 효과음(compose soundEffects) 위치
print(json.dumps(res))
