# Reel 2 (full interview): B&W hook + the whole interview in order, pauses > 0.3 s removed.
# Interviewer questions (role "q") are shown in a card at the top, answers ("a") as captions below.
# Run: python3 timeline.py  -> timeline.json + data.js
import json, re
import wave, numpy as np

FPS = 30
FREEZE = 1.6
HOOK = ("h", 0.0, 4.54)

# (role, src_in, src_out, text, chip)   text None = audio kept, no caption (not recognised)
R = [
    ("q", 0.00, 3.72, "Қайырлы күн, АҚШ-тағы жұмыс жайлы кішігірім сізге сұрақ қойып өтсек.", ""),
    ("q", 6.84, 11.06, "АҚШ-та 5 жыл өмір сүрген екенсіз, сол туралы, тәжірибеңіз туралы айтып берсеңіз.", ""),
    ("q", 11.10, 14.52, "Қалай бардыңыз, қайда оқыдыңыз және қандай жұмыстар атқардыңыз?", ""),
    ("a", 14.55, 17.70, "Ең алғаш мен студент болып барған болатынмын Нью-Йоркқа,", "ҚАЛАЙ БАРДЫҢЫЗ?"),
    ("a", 17.74, 21.36, "Pace University-де, Манхэттенде оқып,", "ҚАЛАЙ БАРДЫҢЫЗ?"),
    ("a", 21.40, 24.82, "екі жыл сол жақта білім алып, одан кейін сол жақта жұмыс жасап,", "ҚАЛАЙ БАРДЫҢЫЗ?"),
    ("a", 26.05, 28.92, "жалпы 5 жыл өмірім Америкада өтті.", "ҚАЛАЙ БАРДЫҢЫЗ?"),
    ("q", 29.55, 31.26, "Қандай жұмыстар атқардыңыз?", ""),
    ("a", 31.30, 33.68, "Жалпы жұмыс таңдамадық.", "ҚАНДАЙ ЖҰМЫСТАР?"),
    ("a", 33.68, 36.56, "Кез келген, бастағанда қандай жұмыстар алдымыздан шықты,", "ҚАНДАЙ ЖҰМЫСТАР?"),
    ("a", 36.58, 43.60, "Ол мувинг бола ма, ол доставка бола ма, ол такси бола ма, интернет, файбер, жалпы офистің жұмыстары.", "ҚАНДАЙ ЖҰМЫСТАР?"),
    ("a", 43.62, 47.40, "Қандай жұмыстар шықты, соның бәрін 5 жылда жасамаған жұмысым қалмады.", "ҚАНДАЙ ЖҰМЫСТАР?"),
    ("a", 47.40, 52.96, "Сөзімнің шынысы, жұмыс таңдап отыратын жағдай болмады, себебі үйге төлеу керек, оқуға төлеу керек, көлікке төлеу керек деген сияқты.", "ҚАНДАЙ ЖҰМЫСТАР?"),
    ("q", 53.80, 59.86, "Үлкен рахмет. Қазіргі таңда компанияның негізгі қызметтері қандай және қай бағытқа басымдық бересіздер?", ""),
    ("a", 60.20, 64.54, "TS Visas компаниясы, есімім Ербол, осы TS Visas компаниясының основателімін.", "КОМПАНИЯ ҚЫЗМЕТІ"),
    ("a", 64.54, 66.96, "Бізде жалпы шет мемлекеттерге виза", "КОМПАНИЯ ҚЫЗМЕТІ"),
    ("a", 67.52, 69.14, "жасаумен айналысамыз,", "КОМПАНИЯ ҚЫЗМЕТІ"),
    ("a", 69.14, 72.34, "сонымен қатар Америка Құрама Штаттарына углубленно, дейді ғой.", "КОМПАНИЯ ҚЫЗМЕТІ"),
    ("a", 72.42, 76.44, "Визадан бастап, аэропорттан күтіп алып, жұмыс тауып беру, үй тауып беру деген сияқты.", "КОМПАНИЯ ҚЫЗМЕТІ"),
    ("a", 76.80, 80.50, "Адаптациямен осылай ерекшеленеміз жалпы біздің виза компаниямыз.", "КОМПАНИЯ ҚЫЗМЕТІ"),
    ("q", 80.74, 88.86, "Үлкен рахмет. Келесі, АҚШ-қа оқуға немесе заңды түрде жұмыс істеуге бару үшін қандай талаптар бар? Және қанша қаржы қажет?", ""),
    ("a", 89.78, 94.57, "Жалпы Америкаға студент болып барам дейтіндерге қатты бір нәрсе керек жоқ,", "ҚАНДАЙ ТАЛАПТАР?"),
    ("a", 94.57, 97.72, "критерийлер керек жоқ, и бағасы да қатты қымбат емес, қолайлы.", "ҚАНДАЙ ТАЛАПТАР?"),
    ("a", 97.82, 102.30, "Сонымен қатар, оқып жұмыс жасауға болады Work and Study бағдарламасы арқылы.", "ҚАНДАЙ ТАЛАПТАР?"),
    ("q", 102.82, 110.46, "Үлкен рахмет жауаптарыңызға. Соңғы сұрақ: клиенттерге виза рәсімдеуден бастап, АҚШ-қа барғаннан кейін қандай қолдау көрсетесіздер?", ""),
    ("a", 110.85, 113.98, None, "ҚАНДАЙ ҚОЛДАУ?"),
    ("a", 113.98, 118.42, "Америкада күтіп алып, сим-картасына апарып, одан кейін 24/7 біз связьда боламыз.", "ҚАНДАЙ ҚОЛДАУ?"),
    ("a", 118.74, 123.36, "Права сдать етуге көмек боламыз, медстраховка жасатуға көмек боламыз, бәрін айтып, көмектесіп,", "ҚАНДАЙ ҚОЛДАУ?"),
    ("a", 123.98, 126.08, "аяғынан тік тұрып кеткенше хабарлы боламыз.", "ҚАНДАЙ ҚОЛДАУ?"),
    ("q", 126.28, 128.30, "Шынайы жауаптарыңызға үлкен рахмет!", ""),
    ("a", 129.30, 132.92, "Кімге де егер Америка Құрама Штаттарына, жалпы шетелге бару керек болса,", ""),
    ("a", 134.22, 136.96, "TS Visas компаниясына хабарласыңыздар, жазыңыздар,", ""),
    ("a", 136.96, 139.32, "есімім Ербол болады, 5 жылдық тәжірибем бар.", ""),
    ("a", 140.50, 142.16, "Көмектесуге әрдайым дайынбыз.", ""),
]

# B-roll anchored to source time: (id, src_start, src_end, broll_src_start, chip)
BROLL_SRC = [
    ("30386", 16.90, 17.74, 3.0, "НЬЮ-ЙОРК"),
    ("48165", 17.74, 21.36, 2.0, "PACE UNIVERSITY"),
    ("28317", 22.70, 23.60, 2.0, "БІЛІМ"),
    ("ph_hollywood", 26.75, 27.85, 0.0, "5 ЖЫЛ АМЕРИКАДА"),
    ("ph_miami", 27.85, 29.00, 0.0, "МАЙАМИ"),
    ("31998", 36.70, 37.50, 1.0, "МУВИНГ"),
    ("31346", 37.50, 38.55, 1.0, "ДОСТАВКА"),
    ("17293", 38.55, 40.25, 1.0, "ТАКСИ"),
    ("47050", 40.25, 42.14, 2.0, "ИНТЕРНЕТ · ФАЙБЕР"),
    ("22961", 42.14, 43.60, 6.0, "ОФИС"),
    ("24354", 49.90, 52.96, 2.0, "ТӨЛЕМДЕР"),
    ("27691", 65.40, 68.60, 3.0, "ВИЗА"),
    ("2305", 69.60, 72.34, 0.5, "КАЛИФОРНИЯ"),
    ("39516", 72.42, 73.38, 8.0, "ВИЗА"),
    ("27752", 73.38, 74.46, 1.0, "ӘУЕЖАЙДАН КҮТІП АЛУ"),
    ("46755", 74.46, 75.22, 1.0, "ЖҰМЫС"),
    ("4029", 75.22, 76.44, 4.0, "ҮЙ"),
    ("49579", 77.00, 80.50, 1.0, "АДАПТАЦИЯ"),
    ("4560", 90.50, 92.80, 1.0, "СТУДЕНТТІК ВИЗА"),
    ("24354", 95.70, 97.72, 9.0, "ҚОЛАЙЛЫ БАҒА"),
    ("50131", 98.60, 102.30, 1.0, "WORK & STUDY"),
    ("27461", 113.98, 115.06, 1.0, "КҮТІП АЛУ"),
    ("47002", 115.06, 116.46, 2.0, "SIM-КАРТА"),
    ("144", 116.70, 118.42, 1.0, "24/7 БАЙЛАНЫС"),
    ("42039", 118.74, 120.20, 2.0, "ПРАВА"),
    ("17469", 120.28, 121.68, 2.0, "МЕДСТРАХОВКА"),
    ("ph_la_night", 130.30, 131.60, 0.0, "АҚШ"),
    ("ph_pilot", 131.60, 133.00, 0.0, "ШЕТЕЛ"),
    ("profile", 134.22, 136.96, 0.0, "WHATSAPP"),
]

_w = wave.open("src/a2_48k.wav"); _x = np.frombuffer(_w.readframes(_w.getnframes()), np.int16).astype(float) / 32768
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
CAP = {110.46: 110.72, 123.36: 123.38}   # her last question runs straight into his answer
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
segs = [HOOK + ("h",)]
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
_seen = {}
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
data = {"fps": FPS, "dur": DUR, "aEnd": A_END, "hookEnd": HOOK[2], "segs": out_segs, "words": words,
        "chunks": chunks, "qblocks": qblocks, "achips": achips, "broll": broll, "cuts": cuts}
open("timeline.json", "w").write(json.dumps(data, ensure_ascii=False, indent=1))
open("data.js", "w").write("window.TL=" + json.dumps(data, ensure_ascii=False) + ";")
print("dur", DUR, "aEnd", A_END, "segments", len(out_segs), "broll", len(broll))
for q in qblocks: print("Q", round(q["s"], 2), round(q["e"], 2), " ".join(words[j]["w"] for j in q["w"]))
for c in achips: print("chip", c)
