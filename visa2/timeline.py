# Reel 2 edit: B&W hook + interview answers. Pauses > 0.3 s are found with silencedetect and removed.
# Run: python3 timeline.py  -> timeline.json + data.js
import json, re, subprocess

FPS = 30
FREEZE = 1.6            # navy end card with CTA after the last word
HOOK = ("h", 0.0, 4.54)  # src/p1.mov (black & white)

# Interview ranges on src/p2.mov: (section, src_in, src_out, text). Text = what is said, for subtitles.
RANGES = [
    (1, 14.55, 17.70, "Ең алғаш мен студент болып барған болатынмын Нью-Йоркқа,"),
    (1, 17.74, 21.36, "Pace University-де, Манхэттенде оқып,"),
    (1, 21.40, 24.82, "екі жыл сол жақта білім алып, одан кейін сол жақта жұмыс жасап,"),
    (1, 26.05, 28.92, "жалпы 5 жыл өмірім Америкада өтті."),
    (2, 31.40, 33.68, "Жалпы жұмыс таңдамадық."),
    (2, 36.58, 43.60, "Ол мувинг бола ма, ол доставка бола ма, ол такси бола ма, интернет, файбер, жалпы офистің жұмыстары."),
    (3, 89.78, 94.57, "Жалпы Америкаға студент болып барам дейтіндерге қатты бір нәрсе керек жоқ,"),
    (3, 94.57, 97.72, "критерийлер керек жоқ, и бағасы да қатты қымбат емес, қолайлы."),
    (3, 97.82, 102.30, "Сонымен қатар, оқып жұмыс жасауға болады Work and Study бағдарламасы арқылы."),
    (4, 60.20, 62.84, "TS Visas компаниясы, есімім Ербол."),
    (4, 64.50, 66.96, "Бізде жалпы шет мемлекеттерге виза"),
    (4, 67.52, 69.14, "жасаумен айналысамыз."),
    (4, 72.42, 76.44, "Визадан бастап, аэропорттан күтіп алып, жұмыс тауып беру, үй тауып беру деген сияқты."),
    (4, 123.98, 126.08, "Аяғынан тік тұрып кеткенше хабарлы боламыз."),
    (5, 129.30, 132.92, "Кімге де егер Америка Құрама Штаттарына, жалпы шетелге бару керек болса,"),
    (5, 134.22, 136.96, "TS Visas компаниясына хабарласыңыздар, жазыңыздар,"),
    (5, 138.16, 139.32, "5 жылдық тәжірибем бар."),
    (5, 140.50, 142.16, "Көмектесуге әрдайым дайынбыз."),
]
SECTION_CHIP = {1: "ҚАЛАЙ БАРДЫҢЫЗ?", 2: "ҚАНДАЙ ЖҰМЫСТАР?", 3: "ҚАНДАЙ ТАЛАПТАР?", 4: "TS VISAS", 5: ""}

# B-roll anchored to source words: (id, src_start, src_end, broll_src_start, chip)
BROLL_SRC = [
    ("30386", 16.90, 17.74, 3.0, "НЬЮ-ЙОРК"),
    ("48165", 17.74, 21.36, 2.0, "PACE UNIVERSITY"),
    ("4442", 26.75, 28.92, 0.5, "5 ЖЫЛ АМЕРИКАДА"),
    ("31998", 36.70, 37.50, 1.0, "МУВИНГ"),
    ("31346", 37.50, 38.55, 1.0, "ДОСТАВКА"),
    ("17293", 38.55, 40.25, 1.0, "ТАКСИ"),
    ("4560", 90.50, 92.80, 1.0, "СТУДЕНТТІК ВИЗА"),
    ("39516", 72.42, 73.38, 8.0, "ВИЗА"),
    ("27752", 73.38, 74.46, 1.0, "ӘУЕЖАЙДАН КҮТІП АЛУ"),
    ("27989", 130.30, 132.92, 2.5, "АҚШ · ШЕТЕЛ"),
    ("41173", 134.22, 136.96, 1.0, "WHATSAPP"),
]

import wave, numpy as np
_w = wave.open("src/a2_48k.wav"); _x = np.frombuffer(_w.readframes(_w.getnframes()), np.int16).astype(float) / 32768
_H = 480; _n = len(_x) // _H
ENV = 20 * np.log10(np.sqrt((_x[:_n * _H].reshape(_n, _H) ** 2).mean(1)) + 1e-9)   # 10 ms RMS, dB
def silences(path, a, b, thr=-33.0, mind=0.3):
    """pauses (start, end) inside [a,b]: 10 ms RMS below thr for >= mind seconds"""
    i0, i1 = int(a * 100), int(b * 100); q = ENV[i0:i1] < thr; out = []; k = 0
    while k < len(q):
        if q[k]:
            j = k
            while j < len(q) and q[j]: j += 1
            if (j - k) / 100 >= mind: out.append((a + k / 100, a + j / 100))
            k = j
        else: k += 1
    return out

KEEP = 0.09   # breath left on each side of a cut
segs = [HOOK + (0,)]
for sec, a, b, text in RANGES:
    parts = [[a, b]]
    for s, e in silences("src/a2_48k.wav", a, b):
        cs, ce = s + KEEP, e - KEEP
        if s <= a + 0.02: cs = a          # leading silence: trim fully up to KEEP before speech
        if e >= b - 0.02: ce = b
        if ce - cs < 0.12: continue
        new = []
        for x, y in parts:
            if ce <= x or cs >= y: new.append([x, y]); continue
            if cs > x: new.append([x, cs])
            if ce < y: new.append([ce, y])
        parts = new
    if len(parts) > 1 and parts[0][1] - parts[0][0] < 0.22: parts = parts[1:]   # breath / question tail
    for x, y in parts:
        if y - x > 0.08: segs.append(("m", round(x, 3), round(y, 3), sec))

VOW = set("аәеёиоөуұүыіэюяAEIOUaeiouyАӘЕЁИОӨУҰҮЫІЭЮЯ")
def syl(w): return max(1, sum(c in VOW for c in w))

out_segs = []; t = 0.0
for c, a, b, sec in segs:
    out_segs.append((c, a, b, round(t, 3), sec)); t += b - a
A_END = round(t, 3); DUR = round(t + FREEZE, 2)

def s2o(st):
    """source time on p2 -> output time; inside a removed pause -> start of next kept part"""
    best = None
    for c, a, b, o, sec in out_segs:
        if c != "m": continue
        if a - 1e-3 <= st <= b + 1e-3: return round(o + st - a, 3)
        if a > st and (best is None or a < best[0]): best = (a, o)
    return round(best[1], 3) if best else A_END

words = []
for sec, a, b, text in RANGES:
    ws = text.split(); tot = sum(syl(w) for w in ws); acc = 0
    # spread syllables over the kept (speech) parts only, so text follows the cut audio
    kept = [(x, y) for c, x, y, o, s in out_segs if c == "m" and x >= a - 1e-3 and y <= b + 1e-3]
    o0, o1 = s2o(kept[0][0]), s2o(kept[-1][1])
    for w in ws:
        s = o0 + (o1 - o0) * acc / tot; acc += syl(w); e = o0 + (o1 - o0) * acc / tot
        words.append({"w": w, "s": round(s, 3), "e": round(e, 3), "sec": sec})

chunks = []; cur = []
for i, w in enumerate(words):
    cur.append(i)
    txt = " ".join(words[j]["w"] for j in cur)
    nxt = words[i + 1] if i + 1 < len(words) else None
    if (re.search(r"[,.?!]$", w["w"]) or len(cur) == 3 or not nxt or len(txt + " " + nxt["w"]) > 24
            or nxt["sec"] != w["sec"]):
        chunks.append(cur); cur = []

broll = [(i, s2o(a), s2o(b), ss, chip) for i, a, b, ss, chip in BROLL_SRC]
broll.sort(key=lambda x: x[1])
broll.append(("22938", A_END, DUR, 2.0, ""))
sections = []
for sec in sorted(SECTION_CHIP):
    ss = [o for c, a, b, o, s in out_segs if s == sec]
    if ss: sections.append((sec, ss[0], SECTION_CHIP[sec]))
cuts = [o for *_, o, s in out_segs[1:]]
data = {"fps": FPS, "dur": DUR, "aEnd": A_END, "hookEnd": HOOK[2], "segs": out_segs, "words": words,
        "chunks": chunks, "broll": broll, "cuts": cuts, "sections": sections}
open("timeline.json", "w").write(json.dumps(data, ensure_ascii=False, indent=1))
open("data.js", "w").write("window.TL=" + json.dumps(data, ensure_ascii=False) + ";")
print("dur", DUR, "aEnd", A_END, "segments", len(out_segs))
print("sections", sections)
for b in broll: print("broll", b)
for ch in chunks: print(round(words[ch[0]]["s"], 2), " ".join(words[j]["w"] for j in ch))
