# Build A-roll (hook B&W + cut interview), voice track, JPEG frames for A-roll and B-roll.
import json, subprocess, os
TL = json.load(open("timeline.json")); FPS = TL["fps"]
os.makedirs("frames/a", exist_ok=True)
def run(*a): subprocess.run(a, check=True)
SRC = {"h": "src/p1.mov", "m": "src/clip.mov"}
fc = []; ins = []
for i, (c, a, b, o, sec) in enumerate(TL["segs"]):
    ins += ["-i", SRC[c]]; d = b - a
    look = "hue=s=0,eq=contrast=1.22:brightness=-0.03," if c == "h" else "eq=contrast=1.04:saturation=1.06,"
    fc.append(f"[{i}:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30,{look}format=yuv420p[v{i}];"
              f"[{i}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aformat=sample_rates=48000:channel_layouts=mono,"
              f"afade=t=in:d=0.02,afade=t=out:st={d-0.03:.3f}:d=0.03[a{i}];")
n = len(TL["segs"])
fc.append("".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a];")
freeze = TL["dur"] - TL["aEnd"]
fc.append(f"[v]tpad=stop_mode=clone:stop_duration={freeze:.3f},fps={FPS}[vo];[a]apad=pad_dur={freeze:.3f}[ao]")
run("ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex", "".join(fc), "-map", "[vo]", "-map", "[ao]",
    "-t", str(TL["dur"]), "-c:v", "libx264", "-crf", "10", "-preset", "fast", "-pix_fmt", "yuv420p",
    "-c:a", "pcm_s16le", "-ar", "48000", "aroll.mov")
# voice: clean + compress so it sits clearly above the music
run("ffmpeg", "-loglevel", "error", "-y", "-i", "aroll.mov", "-vn", "-ac", "1", "-ar", "48000", "-af",
    "highpass=f=85,afftdn=nf=-30,acompressor=threshold=-22dB:ratio=3:attack=5:release=90:makeup=2,"
    "equalizer=f=3000:t=q:w=1:g=2.5", "voice_c.wav")
run("ffmpeg", "-loglevel", "error", "-y", "-i", "aroll.mov", "-q:v", "1", "-qmin", "1", "frames/a/%05d.jpg")
PHOTO_Y = {"hollywood": 0.6, "miami": 1.0, "la_night": 1.0, "pilot": 0.3}   # vertical crop position
CROP_Y = {"2305": "595", "u1": "(ih-oh)*0.7", "u2": "(ih-oh)*0.55", "u3": "(ih-oh)*0.6"}                                                    # user's own clip: keep feet + car
for bid, os_, oe, ss, chip in [b for b in TL["broll"] if b[0] != "profile"]:
    d = oe - os_ + 0.2; os.makedirs(f"frames/{bid}", exist_ok=True)
    if bid.startswith("ph_"):
        name = bid[3:].split("@")[0]
        run("ffmpeg", "-loglevel", "error", "-y", "-loop", "1", "-i", f"photos/{name}.jpg", "-t", f"{d:.2f}",
            "-vf", f"fps={FPS},crop=iw:iw/0.96:0:(ih-iw/0.96)*{PHOTO_Y[name]},scale=1056:1100:flags=lanczos",
            "-q:v", "1", "-qmin", "1", f"frames/{bid}/%04d.jpg")
        continue
    cy = CROP_Y.get(bid.split("@")[0], "(ih-oh)/2")
    run("ffmpeg", "-loglevel", "error", "-y", "-ss", str(ss), "-i", f"broll/{bid.split('@')[0]}.mp4", "-t", f"{d:.2f}",
        "-vf", f"fps={FPS},crop='min(iw,ih*0.96)':'min(ih,iw/0.96)':(iw-ow)/2:{cy},scale=1056:1100:flags=lanczos,eq=saturation=1.05:contrast=1.04",
        "-q:v", "1", "-qmin", "1", f"frames/{bid}/%04d.jpg")
print("ok", len(os.listdir("frames/a")))
