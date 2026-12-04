# Build A-roll (cut pauses), voice track, and JPEG frames for A-roll + B-roll.
import json, subprocess, os
TL = json.load(open("timeline.json")); FPS = TL["fps"]
os.makedirs("frames/a", exist_ok=True)
def run(*a): subprocess.run(a, check=True)
# A-roll: trim+concat with 20 ms audio fades at each cut so cuts are not heard
fc = []; ins = []
for i, (c, a, b, o) in enumerate(TL["segs"]):
    ins += ["-i", f"src/IMG_{c}.MOV"]
    d = b - a
    fc.append(f"[{i}:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30,scale=1080:1920:flags=lanczos,format=yuv420p[v{i}];"
              f"[{i}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={d-0.03:.3f}:d=0.03[a{i}];")
n = len(TL["segs"])
fc.append("".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[v][a];")
freeze = TL["dur"] - TL["aEnd"]
fc.append(f"[v]tpad=stop_mode=clone:stop_duration={freeze:.3f},fps={FPS}[vo];[a]apad=pad_dur={freeze:.3f}[ao]")
run("ffmpeg", "-loglevel", "error", "-y", *ins, "-filter_complex", "".join(fc), "-map", "[vo]", "-map", "[ao]",
    "-t", str(TL["dur"]), "-c:v", "libx264", "-crf", "10", "-preset", "fast", "-pix_fmt", "yuv420p",
    "-c:a", "pcm_s16le", "-ar", "48000", "aroll.mov")
run("ffmpeg", "-loglevel", "error", "-y", "-i", "aroll.mov", "-vn", "-ac", "1", "-ar", "48000", "voice.wav")
run("ffmpeg", "-loglevel", "error", "-y", "-i", "aroll.mov", "-q:v", "1", "-qmin", "1", "frames/a/%05d.jpg")
# B-roll: crop to card aspect 960x1000, a bit of extra size for slow push
for bid, os_, oe, ss, chip in TL["broll"]:
    d = oe - os_ + 0.2; os.makedirs(f"frames/{bid}", exist_ok=True)
    run("ffmpeg", "-loglevel", "error", "-y", "-ss", str(ss), "-i", f"broll/{bid}.mp4", "-t", f"{d:.2f}",
        "-vf", f"fps={FPS},crop=691:720,scale=1056:1100:flags=lanczos,eq=saturation=1.05:contrast=1.04",
        "-q:v", "1", "-qmin", "1", f"frames/{bid}/%04d.jpg")
print("ok", len(os.listdir("frames/a")))
