# Reel 2 (full interview): B&W hook + the whole interview in order, pauses > 0.3 s removed.
# Interviewer questions (role "q") are shown in a card at the top, answers ("a") as captions below.
# Run: python3 timeline.py  -> timeline.json + data.js
import json, re
import wave, numpy as np

FPS = 30
FREEZE = 1.6

R = [
    ("a", 0.00, 3.10, "А что если уже через несколько месяцев вы будете в стране,", ""),
    ("a", 3.12, 4.66, "о которой вы уже давно мечтали?", ""),
    ("a", 5.22, 6.74, "Путешествия, работу, учёбу,", ""),
    ("a", 6.76, 9.46, "новые знакомства, новые возможности.", ""),
    ("a", 9.54, 12.58, "Но для начала надо разобраться с визой и документами.", ""),
    ("a", 12.58, 13.58, "Меня зовут Ербол,", "ЕРБОЛ · ОСНОВАТЕЛЬ TS VISAS"),
    ("a", 13.60, 16.22, "я основатель TS Visas и визовый эксперт.", "ЕРБОЛ · ОСНОВАТЕЛЬ TS VISAS"),
    ("a", 16.32, 19.46, "Я помогу вам разобраться в процессе оформления визы", ""),
    ("a", 19.48, 21.76, "и подготовить все необходимые документы.", ""),
    ("a", 21.90, 23.20, "Оставляйте заявку внизу,", ""),
    ("a", 23.22, 26.50, "и мы определим, с чего начать ваш путь за границей.", ""),
]

BROLL_SRC = [
    ("ph_pilot", 5.22, 5.86, 0.0, "ПУТЕШЕСТВИЯ"),
    ("22961", 5.86, 6.24, 6.0, "РАБОТА"),
    ("48165", 6.24, 6.76, 2.0, "УЧЁБА"),
    ("46755", 6.76, 7.88, 1.0, "ЗНАКОМСТВА"),
    ("ph_hollywood", 7.88, 9.46, 0.0, "ВОЗМОЖНОСТИ"),
    ("27691", 10.66, 12.58, 3.0, "ВИЗА И ДОКУМЕНТЫ"),
    ("39516", 17.90, 19.46, 8.0, "ОФОРМЛЕНИЕ ВИЗЫ"),
    ("46977", 19.48, 21.76, 3.0, "ДОКУМЕНТЫ"),
    ("profile", 21.90, 23.80, 0.0, "WHATSAPP"),
    ("27989", 24.70, 26.50, 2.5, "ЗА ГРАНИЦУ"),
]

_w = wave.open("src/a_48k.wav"); _x = np.frombuffer(_w.readframes(_w.getnframes()), np.int16).astype(float) / 32768
_H = 480; _n = len(_x) // _H
ENV = 20 * np.log10(np.sqrt((_x[:_n * _H].reshape(_n, _H) ** 2).mean(1)) + 1e-9)   # 10 ms RMS, dB
def silences(a, b, thr=-33.0, mind=0.3):
    i0, i1 = int(a * 100), int(b * 100); q = ENV[i0:i1] < thr; out = []; k = 0
    while k < len(q):
        if q[k]:
            j = k
            while j < len(q) and q[j]: j += 1
            if (j - k) / 100 >= mind: out.append((a + k / 100, a + j / 100))
            k = j
        else: k += 1
    return out

KEEP = 0.09
# extend each range end to where speech really stops (word timestamps end early): stop at >= 0.12 s below -33 dB,
# then leave a small tail; the next range starts no earlier than that.
CAP = {}   # her last question runs straight into his answer
def _quiet(t): return all(ENV[int(t * 100) + k] < -33.0 for k in range(12))
_ord = sorted(range(len(R)), key=lambda k: R[k][1])
for _p, _k in enumerate(_ord):
    role, a, b, text, chip = R[_k]
    if _p + 1 < len(_ord) and R[_ord[_p + 1]][1] - b < 0.1 and R[_ord[_p + 1]][0] == role: continue   # back-to-back split of one sentence
    e = b
    while e < b + 0.8 and not _quiet(e): e += 0.01
    e = round(e + 0.1, 3)
    if _p + 1 < len(_ord) and R[_ord[_p + 1]][0] == role: e = min(e, R[_ord[_p + 1]][1] - 0.02)
    e = min(e, CAP.get(b, 999))
    R[_k] = (role, a, e, text, chip)
    if _p + 1 < len(_ord):
        n = _ord[_p + 1]; r2 = R[n]
        if r2[1] < e: R[n] = (r2[0], e, max(r2[2], e + 0.3)) + r2[3:]
segs = []
for ri, (role, a, b, text, chip) in enumerate(R):
    parts = [[a, b]]
    for s, e in silences(a, b):
        cs, ce = s + KEEP, e - KEEP
        if s <= a + 0.02: cs = a
        if e >= b - 0.02: ce = b
        if ce - cs < 0.12: continue
        new = []
        for x, y in parts:
            if ce <= x or cs >= y: new.append([x, y]); continue
            if cs > x: new.append([x, cs])
            if ce < y: new.append([ce, y])
        parts = new
    if len(parts) > 1 and parts[0][1] - parts[0][0] < 0.22: parts = parts[1:]
    for x, y in parts:
        if y - x > 0.08: segs.append(("m", round(x, 3), round(y, 3), ri))

out_segs = []; t = 0.0
for c, a, b, ri in segs:
    out_segs.append((c, a, b, round(t, 3), ri)); t += b - a
A_END = round(t, 3); DUR = round(t + FREEZE, 2)

def s2o(st):
    best = None
    for c, a, b, o, ri in out_segs:
        if c != "m": continue
        if a - 1e-3 <= st <= b + 1e-3: return round(o + st - a, 3)
        if a > st and (best is None or a < best[0]): best = (a, o)
    return round(best[1], 3) if best else A_END

VOW = set("аәеёиоөуұүыіэюяAEIOUaeiouyАӘЕЁИОӨУҰҮЫІЭЮЯ0123456789")
def syl(w): return max(1, sum(c in VOW for c in w))

words = []; qblocks = []; rspan = {}
for ri, (role, a, b, text, chip) in enumerate(R):
    kept = [(o, o + y - x) for c, x, y, o, r in out_segs if r == ri]
    if not kept: continue
    o0, o1 = kept[0][0], kept[-1][1]; rspan[ri] = (o0, o1)
    if not text: continue
    ws = text.split(); tot = sum(syl(w) for w in ws); acc = 0; idx = []
    for w in ws:
        s = o0 + (o1 - o0) * acc / tot; acc += syl(w); e = o0 + (o1 - o0) * acc / tot
        idx.append(len(words)); words.append({"w": w, "s": round(s, 3), "e": round(e, 3), "role": role, "r": ri})
    if role == "q":
        if qblocks and qblocks[-1]["r"] == ri - 1: qblocks[-1]["w"] += idx; qblocks[-1]["e"] = o1; qblocks[-1]["r"] = ri
        else: qblocks.append({"s": o0, "e": o1, "w": idx, "r": ri})

# answer caption chunks (max 3 words / 24 chars, break at punctuation and between ranges)
chunks = []; cur = []
aw = [i for i, w in enumerate(words) if w["role"] == "a"]
for k, i in enumerate(aw):
    cur.append(i); w = words[i]
    txt = " ".join(words[j]["w"] for j in cur)
    nxt = words[aw[k + 1]] if k + 1 < len(aw) else None
    if (re.search(r"[,.?!:]$", w["w"]) or len(cur) == 3 or not nxt or len(txt + " " + nxt["w"]) > 24 or nxt["r"] != w["r"]):
        chunks.append(cur); cur = []

broll = [(i, s2o(a), s2o(b), ss, chip) for i, a, b, ss, chip in BROLL_SRC]
broll.sort(key=lambda x: x[1])
_seen = {}  # unique ids for repeated clips
for k, b in enumerate(broll):
    n = _seen.get(b[0], 0); _seen[b[0]] = n + 1
    if n: broll[k] = (f"{b[0]}@{n}",) + tuple(b[1:])
broll.append(("22938", A_END, DUR, 2.0, ""))
# answer chips: (start, end, label)
achips = []
for ri, (role, a, b, text, chip) in enumerate(R):
    if role == "a" and chip and ri in rspan:
        if achips and achips[-1][2] == chip: achips[-1][1] = rspan[ri][1]
        else: achips.append([rspan[ri][0], rspan[ri][1], chip])
cuts = [o for c, a, b, o, r in out_segs[1:]]
data = {"fps": FPS, "dur": DUR, "aEnd": A_END, "hookEnd": round(s2o(5.22) - 0.08, 3), "segs": out_segs, "words": words,
        "chunks": chunks, "qblocks": qblocks, "achips": achips, "broll": broll, "cuts": cuts}
open("timeline.json", "w").write(json.dumps(data, ensure_ascii=False, indent=1))
open("data.js", "w").write("window.TL=" + json.dumps(data, ensure_ascii=False) + ";")
print("dur", DUR, "aEnd", A_END, "segments", len(out_segs), "broll", len(broll))
for q in qblocks: print("Q", round(q["s"], 2), round(q["e"], 2), " ".join(words[j]["w"] for j in q["w"]))
for c in achips: print("chip", c)
