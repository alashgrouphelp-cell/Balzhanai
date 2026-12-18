"""Builds index.html: word timings estimated from syllables + voice peaks, snapped to pauses.

Run: python3 build.py   (needs numpy; reads script.txt and assets/peaks.npy)
"""
import json
import numpy as np

VOWELS = set("аәеиоөұүуыіэюяёaeiouy")
SPOKEN = {"1,8": 6, "7,6": 6, "FIRST": 1, "CONCRETE": 2, "COMPANY": 3, "ГОСТ": 1, "WhatsApp-қа": 3}
# Sentence ends snapped to pauses measured in the voice track (seconds).
SENT_END = [6.15, 9.75, 16.15, 20.15, 24.0, 28.75, 35.2, 36.6]
SPEECH_START = 0.12
KEYWORDS = {"FIRST", "CONCRETE", "COMPANY", "жабын", "плиталары", "беріктігі", "сапасының",
            "1,8", "7,6", "метрден", "метрге", "ГОСТ", "делдалсыз,", "тікелей", "зауыттан",
            "WhatsApp-қа", "жүктемеге", "төтеп", "тиімді", "бағамен"}
VIDEO_LEN = 37.34
TOTAL = 40.6


def syl(w):
    s = SPOKEN.get(w.strip("!,."))
    return s if s is not None else max(1, sum(c.lower() in VOWELS for c in w))


lines = [l.split() for l in open("script.txt", encoding="utf-8") if l.strip()]
peaks = np.load("assets/peaks.npy")

words = []
start = SPEECH_START
for si, toks in enumerate(lines):
    end = SENT_END[si]
    ws = []
    for t in toks:
        if t == "—":
            ws[-1]["text"] += " —"
            continue
        ws.append({"text": t, "s": syl(t), "sent": si})
    # linear by syllables inside a sentence (peak warping proved too noisy)
    cp = np.array([start, end])
    idx = np.linspace(0, 1, len(cp))
    tot = sum(w["s"] for w in ws)
    c = 0
    for w in ws:
        w["start"] = round(float(np.interp(c / tot, idx, cp)), 2)
        c += w["s"]
        w["end"] = round(float(np.interp(c / tot, idx, cp)), 2)
    words += ws
    start = end + 0.12

# caption groups: grow until the group can be read (~1 s), break at punctuation
# and sentence ends, cap at 4 words / 30 letters
MIN_DUR, MAX_WORDS, MAX_CHARS = 1.0, 4, 30
FORCE_BREAK_BEFORE = {"WhatsApp-қа"}
groups, cur = [], []
for i, w in enumerate(words):
    if cur and (len(cur) == MAX_WORDS or sum(len(x["text"]) + 1 for x in cur) + len(w["text"]) > MAX_CHARS):
        groups.append(cur)
        cur = []
    if cur and w["text"] in FORCE_BREAK_BEFORE:
        groups.append(cur)
        cur = []
    cur.append(w)
    last = i == len(words) - 1
    sent_break = last or words[i + 1]["sent"] != w["sent"]
    dur = w["end"] - cur[0]["start"]
    if sent_break or (w["text"][-1] in ",.!—" and dur >= 0.7) or dur >= MIN_DUR:
        groups.append(cur)
        cur = []
# a too-short sentence tail joins the group before it when it fits
for gi in range(len(groups) - 1, 0, -1):
    g, prev = groups[gi], groups[gi - 1]
    if (g[-1]["end"] - g[0]["start"] < 0.6 and prev[-1]["sent"] == g[0]["sent"]
            and len(prev) + len(g) <= MAX_WORDS + 1
            and sum(len(x["text"]) + 1 for x in prev + g) <= MAX_CHARS + 4):
        groups[gi - 1] = prev + g
        del groups[gi]

json.dump(words, open("assets/words.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

cap_html, cap_js = [], []
for gi, g in enumerate(groups):
    gs = g[0]["start"] - 0.05
    ge = groups[gi + 1][0]["start"] - 0.05 if gi + 1 < len(groups) else g[-1]["end"] + 0.25
    ge = min(ge, g[-1]["end"] + 0.6)
    spans = []
    for w in g:
        key = w["text"].strip("!,.") in {k.strip(",") for k in KEYWORDS}
        txt = w["text"].upper().replace("WHATSAPP-ҚА", "WHATSAPP-ҚА")
        spans.append(f'<span class="w{" k" if key else ""}">{txt}</span>')
    cap_html.append(
        f'      <div id="cap{gi}" class="clip cap" data-start="{gs:.2f}" data-duration="{ge - gs:.2f}" '
        f'data-track-index="5"><div class="cap-in">{" ".join(spans)}</div></div>'
    )
    cap_js.append(
        f'tl.fromTo("#cap{gi} .cap-in", {{opacity:0, scale:0.82, y:18}}, '
        f'{{opacity:1, scale:1, y:0, duration:0.16, ease:"back.out(2.2)"}}, {gs:.2f});'
    )

html = open("template.html.tpl", encoding="utf-8").read()
html = html.replace("<!--CAPTIONS-->", "\n".join(cap_html)).replace("//CAPTIONS_JS", "\n      ".join(cap_js))
html = html.replace("__TOTAL__", str(TOTAL)).replace("__VIDEO_LEN__", str(VIDEO_LEN))
open("index.html", "w", encoding="utf-8").write(html)
for gi, g in enumerate(groups):
    print(f"{g[0]['start']:6.2f}-{g[-1]['end']:6.2f}  " + " ".join(w["text"] for w in g))
