# Single source of truth for the edit: A-roll cuts, words, B-roll, chips.
# Run: python3 timeline.py  -> writes data.js (for index.html) and timeline.json (for build/sound)
import json, re

FPS = 30
# (clip, src_in, src_out)  pauses > 0.3 s removed between segments
SEGS = [
    ("2578", 0.31, 4.36),
    ("2578", 4.56, 5.82),
    ("2578", 6.02, 10.33),
    ("2578", 10.54, 12.64),
    ("2579", 0.12, 5.31),
    ("2581", 0.35, 3.41),
    ("2581", 3.64, 5.62),
]
FREEZE = 1.4   # end card (navy + NYC clip + CTA) after the last word

# phrases: (clip, src_start, src_end, text) ; words spread by syllables inside
PHRASES = [
    ("2578", 0.38, 1.73, "Шетелге барғыңыз келеді,"),
    ("2578", 1.99, 3.61, "бірақ виза ала алмай қаламын деп"),
    ("2578", 3.72, 4.30, "қорқасыз ба?"),
    ("2578", 4.62, 5.75, "Қандай құжаттар қажет?"),
    ("2578", 6.08, 7.43, "Қай елге баруға болады?"),
    ("2578", 7.61, 10.27, "Шетелде заңды түрде қалай жұмыс істеуге болады?"),
    ("2578", 10.60, 12.58, "Осы сұрақтардың жауабын бірге табамыз."),
    ("2579", 0.17, 2.81, "Сіздің мақсатыңызға қарай қолайлы бағытты қарастырып,"),
    ("2579", 2.93, 5.25, "құжаттарды дұрыс дайындауға көмектесемін."),
    ("2581", 0.41, 1.29, "Артық әңгіме жоқ,"),
    ("2581", 1.54, 3.35, "нақты ақпарат пен кәсіби кеңес!"),
    ("2581", 3.70, 5.54, "Толық ақпарат үшін ватсапқа жазыңыз"),
]
# caption chunks: indices of words per screen are built automatically (max 3 words / 24 chars)

# B-roll on the output timeline: (id, out_start, out_end, src_start, chip)
BROLL = [
    ("23146", 2.90, 4.05, 6.0, "ВИЗА"),
    ("46977", 4.05, 5.31, 3.0, "ҚҰЖАТТАР"),
    ("3298",  5.31, 6.95, 4.0, "ҚАЙ ЕЛГЕ?"),
    ("4442",  6.95, 9.62, 0.5, "ЗАҢДЫ ЖҰМЫС"),
    ("27989", 11.72, 14.30, 2.5, "ҚОЛАЙЛЫ БАҒЫТ"),
    ("39516", 14.30, 16.91, 8.0, "ҚҰЖАТТАРДЫ ДАЙЫНДАУ"),
]

VOW = set("аәеёиоөуұүыіэюяАӘЕЁИОӨУҰҮЫІЭЮЯ")
def syl(w): return max(1, sum(c in VOW for c in w))

# map source time -> output time
out_segs = []
t = 0.0
for c, a, b in SEGS:
    out_segs.append((c, a, b, t)); t += b - a
A_END = t
DUR = round(t + FREEZE, 2)

def s2o(clip, st):
    for c, a, b, o in out_segs:
        if c == clip and a - 0.05 <= st <= b + 0.05:
            return round(o + min(max(st, a), b) - a, 3)
    raise ValueError((clip, st))

words = []
for clip, a, b, text in PHRASES:
    ws = text.split(); tot = sum(syl(w) for w in ws); acc = 0
    for w in ws:
        s = a + (b - a) * acc / tot; acc += syl(w); e = a + (b - a) * acc / tot
        words.append({"w": w, "s": s2o(clip, s), "e": s2o(clip, e)})

# chunk words into caption screens (break at punctuation, max 3 words / 24 chars)
chunks = []; cur = []
for i, w in enumerate(words):
    cur.append(i)
    txt = " ".join(words[j]["w"] for j in cur)
    end_punct = re.search(r"[,.?!]$", w["w"])
    nxt = words[i + 1]["w"] if i + 1 < len(words) else ""
    if end_punct or len(cur) == 3 or len(txt + " " + nxt) > 24 or not nxt:
        chunks.append(cur); cur = []

cuts = [o for _, _, _, o in out_segs[1:]]
BROLL.append(("22938", round(A_END, 3), DUR, 2.0, ""))
data = {"fps": FPS, "dur": DUR, "aEnd": round(A_END, 3), "segs": out_segs, "words": words,
        "chunks": chunks, "broll": BROLL, "cuts": cuts}
open("timeline.json", "w").write(json.dumps(data, ensure_ascii=False, indent=1))
open("data.js", "w").write("window.TL=" + json.dumps(data, ensure_ascii=False) + ";")
print("dur", DUR, "cuts", cuts)
for ch in chunks: print(round(words[ch[0]]["s"], 2), " ".join(words[j]["w"] for j in ch))
