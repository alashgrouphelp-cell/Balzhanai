# BARAKA giveaway reel (ұтыс)

Raw selfie video (720x1280, 38 s) → edited 1080x1920 30 fps reel, `out/baraka_utys_reel.mp4`.

- `edit.json`: the cuts (pauses and camera-flip flashes removed) with a punch-in zoom per segment.
- `build_base.py`: trims, zooms, upscales, grades and cleans the voice → base video.
- `align.py` + `spoken.txt`: forced alignment (MMS-300m aligner, ONNX) of the spoken text, chunked between pauses; gives the word starts used as caption cues.
- `overlay.html` / `overlay.js`: the graphics.
  - Captions in the zauyt reel style.
  - The «ҰТЫС» badge.
  - The «Қатысу шарттары» title card.
  - The conditions checklist.
  - The «28 желтоқсан» date.
  - Cue times are source seconds from a Whisper transcript, mapped through the cuts.
- `render_overlay.js`: transparent PNG frames of the overlay.
- `sfx.py`: SFX only (no music), driven by the overlay cues.
- The final mux: voice at loudnorm −15 plus SFX, about −14.8 LUFS.

## Cover
`cover/cover.html`: products cut out (birefnet) from the client photos, hands removed; render with `node cover/shot.js cover.html ../out/baraka_utys_cover.png`.
