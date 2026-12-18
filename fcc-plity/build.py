"""Builds index.html from captions.txt, timed to the speaker's words.

Word times come from Whisper large-v3 (assets/whisper.json: "full" pass for the
start, "tail" pass for the ending, where the full pass loses its way). Each
caption word is matched to a recognised word by sequence alignment.

Run: python3 build.py
"""
import difflib
import html
import json

VIDEO_LEN = 37.34
END_START = 37.25          # end card comes in after the last spoken word
END_DUR = 3.6
TAIL_FROM = 30.5           # use the "tail" pass from here on
COUNT_FROM = {"1,8": 1.0, "7,6": 1.8}   # numbers roll up in 0,1 steps
PAGE_LEAD = 0.08           # page shows this much before its first word
MAX_HOLD = 1.2             # longest a page stays after its last word

# ---- recognised words ----------------------------------------------------
wh = json.load(open("assets/whisper.json", encoding="utf-8"))
rec = [w for w in wh["full"] if w["start"] < TAIL_FROM] + [w for w in wh["tail"] if w["start"] >= TAIL_FROM]


def norm(s):
    return "".join(c for c in s.lower() if c.isalnum())


# ---- caption pages -------------------------------------------------------
pages, cur = [], []
for raw in open("captions.txt", encoding="utf-8"):
    line = raw.strip()
    if line.startswith("#"):
        continue
    if not line:
        if cur:
            pages.append(cur)
            cur = []
        continue
    style, text = line.split(":", 1)
    toks = text.split()
    words = []
    for t in toks:
        if t == "—" and words:
            words[-1]["text"] += " —"
        else:
            words.append({"text": t})
    cur.append({"style": style.strip(), "words": words})
if cur:
    pages.append(cur)

cap_words = [w for p in pages for ln in p for w in ln["words"]]

# ---- align caption words to recognised words (Needleman-Wunsch) ----------
n, m = len(cap_words), len(rec)
GAP = 0.6
score = [[0.0] * (m + 1) for _ in range(n + 1)]
back = [[None] * (m + 1) for _ in range(n + 1)]
for i in range(1, n + 1):
    score[i][0] = i * GAP
    back[i][0] = "up"
for j in range(1, m + 1):
    score[0][j] = j * GAP
    back[0][j] = "left"
for i in range(1, n + 1):
    a = norm(cap_words[i - 1]["text"])
    for j in range(1, m + 1):
        b = norm(rec[j - 1]["text"])
        sim = difflib.SequenceMatcher(None, a, b).ratio() if a and b else 0.0
        if any(ch.isdigit() for ch in a) and any(ch.isdigit() for ch in b):
            sim = max(sim, 0.8)
        opts = [(score[i - 1][j - 1] + (1 - sim) * 1.4, "diag"),
                (score[i - 1][j] + GAP, "up"),
                (score[i][j - 1] + GAP, "left")]
        score[i][j], back[i][j] = min(opts)
i, j, match = n, m, {}
while i > 0 or j > 0:
    mv = back[i][j]
    if mv == "diag":
        match[i - 1] = j - 1
        i, j = i - 1, j - 1
    elif mv == "up":
        i -= 1
    else:
        j -= 1

prev_j = -1
for k, w in enumerate(cap_words):
    if k in match:
        j = match[k]
        # recognised words skipped just before this match belong to it
        # ("бірде 8" -> "1,8", "дәлді алсыз" -> "делдалсыз")
        first = prev_j + 1 if (j - prev_j) in (2, 3) and k - 1 in match else j
        w["start"] = rec[first]["start"]
        w["end"] = rec[j]["end"]
        prev_j = j
# unmatched words: spread between their matched neighbours
for k, w in enumerate(cap_words):
    if "start" in w:
        continue
    prev = next((cap_words[x] for x in range(k - 1, -1, -1) if "start" in cap_words[x]), None)
    nxt = next((cap_words[x] for x in range(k + 1, n) if "start" in cap_words[x]), None)
    lo = prev["end"] if prev else 0.1
    hi = nxt["start"] if nxt else lo + 0.4
    if prev and hi - lo < 0.15:
        # no gap left: the word was swallowed by the one before it
        lo = round((prev["start"] + prev["end"]) / 2, 2)
    run = [x for x in range(k, n) if "start" not in cap_words[x]]
    run = run[: next((r for r, x in enumerate(run) if x != k + r), len(run))]
    for r, x in enumerate(run):
        cap_words[x]["start"] = round(lo + (hi - lo) * r / len(run), 2)
        cap_words[x]["end"] = round(lo + (hi - lo) * (r + 1) / len(run), 2)
# a word never starts before the one before it
for k in range(1, n):
    cap_words[k]["start"] = max(cap_words[k]["start"], cap_words[k - 1]["start"] + 0.05)
cap_words[0]["start"] = max(cap_words[0]["start"], 0.15)

# ---- html -----------------------------------------------------------------


def big_size(text):
    letters = len(text)
    return int(max(84, min(200 if letters <= 4 else 150, 880 / (0.82 * letters))))


# entrance per line style: (from, to-without-closing-brace, duration, ease)
ENTRANCE = {
    "big": ("{opacity:0, scale:1.35}", "{opacity:1, scale:1", 0.22, '"back.out(2.4)"'),
    "small": ("{opacity:0, y:12}", "{opacity:1, y:0", 0.16, '"power2.out"'),
    "script": ("{opacity:0, x:-70}", "{opacity:1, x:0", 0.32, '"power3.out"'),       # slides in from the left
    "scriptsoft": ("{opacity:0, x:70}", "{opacity:1, x:0", 0.32, '"power3.out"'),    # slides in from the right
}
HOOK_GAP = 0.3   # on the hook page each line waits for the one before it to land

# hook page: lines come one after another, not all in the first second
hook_t = None
for ln in pages[0]:
    for w in ln["words"]:
        if hook_t is not None:
            w["start"] = round(max(w["start"], hook_t), 2)
    hook_t = ln["words"][-1]["start"] + HOOK_GAP

cap_html, cap_js, report = [], [], []
wid = 0
for pi, page in enumerate(pages):
    first = page[0]["words"][0]["start"]
    last = page[-1]["words"][-1]["end"]
    nxt_first = pages[pi + 1][0]["words"][0]["start"] if pi + 1 < len(pages) else END_START + 0.05
    ps = round(max(0.1, first - PAGE_LEAD), 2)
    pe = round(min(nxt_first - PAGE_LEAD - 0.02, last + MAX_HOLD), 2)
    lines_html = []
    for ln in page:
        spans = []
        for wi, w in enumerate(ln["words"]):
            txt = w["text"].upper() if ln["style"] == "big" else w["text"]
            sep = "" if wi == len(ln["words"]) - 1 or w["text"].endswith("-") else " "
            num = w["text"] in COUNT_FROM
            spans.append(f'<span id="w{wid}" class="w{" num" if num else ""}">{html.escape(txt)}</span>{sep}')
            if num:
                nxt_w = cap_words[cap_words.index(w) + 1]["start"] if w is not cap_words[-1] else w["start"] + 0.6
                target = float(w["text"].replace(",", "."))
                cap_js.append(
                    f'(() => {{ const el = document.getElementById("w{wid}"), c = {{ v: {COUNT_FROM[w["text"]]} }}; '
                    f'tl.fromTo(c, {{ v: {COUNT_FROM[w["text"]]} }}, {{ v: {target}, duration: {max(0.3, nxt_w - w["start"] - 0.05):.2f}, ease: "power1.out", '
                    f'onUpdate: () => {{ el.textContent = (Math.round(c.v * 10) / 10).toFixed(1).replace(".", ","); }} }}, {w["start"]:.2f}); }})();')
            frm, to, dur, ease = ENTRANCE[ln["style"]]
            cap_js.append(f'tl.fromTo("#w{wid}", {frm}, {to}, duration:{dur}, ease:{ease}}}, {w["start"]:.2f});')
            wid += 1
        style = ""
        if ln["style"] == "big":
            style = f' style="font-size:{big_size(" ".join(w["text"] for w in ln["words"]))}px"'
        lines_html.append(f'<div class="ln {ln["style"]}"{style}>{"".join(spans)}</div>')
    cap_html.append(f'      <div id="page{pi}" class="clip page" data-start="{ps}" data-duration="{round(pe - ps, 2)}" '
                    f'data-track-index="5">{"".join(lines_html)}</div>')
    cap_js.append(f'tl.to("#page{pi}", {{opacity:0, duration:0.12, ease:"power2.in"}}, {pe - 0.12:.2f});')
    report.append(f"{ps:6.2f}-{pe:6.2f}  " + " / ".join(" ".join(f'{w["text"]}@{w["start"]:.2f}' for w in ln["words"]) for ln in page))

tpl = open("template.html.tpl", encoding="utf-8").read()
out = (tpl.replace("<!--CAPTIONS-->", "\n".join(cap_html))
          .replace("//CAPTIONS_JS", "\n      ".join(cap_js))
          .replace("__TOTAL__", f"{END_START + END_DUR:.2f}")
          .replace("__VIDEO_LEN__", str(VIDEO_LEN))
          .replace("__END_START__", str(END_START))
          .replace("__END_DUR__", str(END_DUR)))
open("index.html", "w", encoding="utf-8").write(out)
json.dump(cap_words, open("assets/caption_words.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("\n".join(report))
print("unmatched:", [w["text"] for k, w in enumerate(cap_words) if k not in match])
