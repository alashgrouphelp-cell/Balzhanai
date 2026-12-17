# BARAKA zauyt — 2014 version

- Base: the captioned edit (`dd3c172b…mp4`), picture and captions unchanged.
- Audio: the new voiceover edit (`5afb4cd8…mp4`, says "2014"), delayed 25 ms.
- Counter: in frames 522–556 the year counter showed 2015. It is now held at 2014.
  - Clean plates were taken from the uncaptioned edit (SIFT-aligned).
  - `fix_counter_static.py` handles the static frames; `fix_counter_exit.py` handles the blur/fade exit frames.
- The new VO is 0.2 s longer, so 6 frames were duplicated in the counter shot (527, 531, 535, 539, 543, 547). Everything after it keeps its original sync.
- Output: `out/baraka_zauyt_2014.mp4` (720x1280, 30 fps, 2088 frames, 69.6 s).
