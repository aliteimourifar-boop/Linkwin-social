#!/usr/bin/env python3
"""LinkWin daily Reel, 6 Dec 2026 — Original B/L vs telex release vs sea waybill.

ART DIRECTION
  "Surrender Desk" — a tabletop shipping-agency desk film. A real oak desktop
  (licensed photograph), cream bills of lading and a pale sea waybill that
  actually travel, fan, stack and flip, and a rubber stamp that comes down
  and bites the paper on the beat. Not a typographic board, not clip-art
  geometry, not Ken Burns still plates, and not live ship-deck footage.
Palette: oak (photograph), cream paper #F3EBDC, navy ink #1B242E, brass
  #B08A4A, stamp pad #8E2E28, pale waybill #E4EAF0, type #F6F3EC.
Type: Newsreader 650/700 (titles) + Source Sans 3 500/600 (supporting);
  IBM Plex Sans / Plex Mono are not required on the documents (Source Sans 3).
Music: Diego Nava, "Swing is the Answer", Mixkit Stock Music Free License,
  https://assets.mixkit.co/music/526/526.mp3, from 0.035 s, 9 bars at a
  felt 89.105 BPM (librosa eighth-pulses 178.21), ~24.24 s.
Imagery: photos/reel-oak-desk-warby.jpg — William Warby, Oak Texture,
  CC BY 2.0. Documents and stamps are typographic props, not photographs
  of real issued bills.
Logo: official signature, all-white #F6F3EC at 66% opacity, drop-shadow only,
  left 88 / top 1478, --lw-sig-h:50px, fade 1.0–2.2 s, held through the end card.
Facts (fetched 6 Dec 2026): ITIC Guidelines for the Release of Cargoes;
  TT Club, TT Talk "Telex release by email", 2 July 2009; CMI Uniform Rules
  for Sea Waybills, Rule 7. No invented legal rules.
"""
from __future__ import annotations
import base64, json, os, subprocess, sys
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from linkwin_mark import MARK_CSS, signature  # noqa: E402

DATE = "2026-12-06"
CHROME = os.environ.get("CHROME", "/usr/bin/google-chrome")
OUT = ROOT / "posts" / DATE
REEL = OUT / "reel"
AUDIO_SRC = OUT / "audio" / "diego-nava-swing-is-the-answer.mp3"
DESK = ROOT / "photos" / "reel-oak-desk-warby.jpg"
SCENE = REEL / "scene.html"
FONT_NR = "/usr/share/fonts/truetype/sand-box/google/Newsreader/Newsreader-VariableFont_opsz,wght.ttf"
FONT_NR_I = "/usr/share/fonts/truetype/sand-box/google/Newsreader/Newsreader-Italic-VariableFont_opsz,wght.ttf"
FONT_SS = "/usr/share/fonts/truetype/sand-box/google/Source Sans 3/SourceSans3-VariableFont_wght.ttf"

PULSE = 60.0 / 178.21
BAR = 8 * PULSE
AUDIO_IN = 0.035
N_BARS = 9
DURATION = N_BARS * BAR
FPS = 60
B = [i * BAR for i in range(N_BARS + 2)]

def scene_html() -> str:
    html = SCENE.read_text(encoding="utf-8")
    desk_uri = "data:image/jpeg;base64," + base64.b64encode(DESK.read_bytes()).decode("ascii")
    repl = {
        "__DESK_URI__": desk_uri,
        "__MARK_CSS__": MARK_CSS,
        "__LOGO__": signature(),
        "__FONT_NR__": FONT_NR,
        "__FONT_NR_I__": FONT_NR_I,
        "__FONT_SS__": FONT_SS,
        "__BAR__": f"{BAR:.6f}",
    }
    for k, v in repl.items():
        html = html.replace(k, v)
    return html


def launch_page(p):
    b = p.chromium.launch(executable_path=CHROME, args=["--font-render-hinting=none", "--force-color-profile=srgb"])
    ctx = b.new_context(viewport={"width": 1080, "height": 1920}, device_scale_factor=1)
    page = ctx.new_page()
    page.set_content(scene_html(), wait_until="networkidle")
    page.evaluate("() => document.fonts.ready")
    # let the desk image decode
    page.wait_for_timeout(120)
    return b, page


def frame_png(page, t: float) -> bytes:
    page.evaluate("(t) => window.setTime(t)", t)
    return page.screenshot(type="png")


def render_preview(times, dest: Path):
    dest.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b, page = launch_page(p)
        for t in times:
            dest.joinpath(f"t{t:05.2f}.png").write_bytes(frame_png(page, t))
            print("preview", t, flush=True)
        b.close()


def loudnorm_audio(src: Path, dest: Path, duration: float, start: float):
    fade_out_start = max(0.0, duration - 1.6)
    cmd1 = [
        "ffmpeg", "-y", "-v", "info",
        "-ss", f"{start:.3f}", "-i", str(src),
        "-t", f"{duration:.3f}",
        "-af", f"afade=t=in:st=0:d=0.30,afade=t=out:st={fade_out_start:.3f}:d=1.6,loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json",
        "-f", "null", "-",
    ]
    proc = subprocess.run(cmd1, capture_output=True, text=True)
    text = proc.stderr
    i, j = text.rfind("{"), text.rfind("}")
    if i == -1:
        raise SystemExit(f"loudnorm meas failed: {proc.stderr[-2000:]}")
    meas_txt = text[i:j + 1]
    (REEL / "loudnorm-meas.json").write_text(meas_txt)
    m = json.loads(meas_txt)
    af = (
        f"afade=t=in:st=0:d=0.30,afade=t=out:st={fade_out_start:.3f}:d=1.6,"
        f"loudnorm=I=-14:TP=-1.0:LRA=11:"
        f"measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
        f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:"
        f"offset={m['target_offset']}:linear=true"
    )
    subprocess.run([
        "ffmpeg", "-y", "-v", "error",
        "-ss", f"{start:.3f}", "-i", str(src),
        "-t", f"{duration:.3f}", "-af", af,
        "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
        str(dest),
    ], check=True)
    print("audio", dest, meas_txt.replace("\n", " "), flush=True)


def render_full():
    REEL.mkdir(parents=True, exist_ok=True)
    nframes = int(round(DURATION * FPS))
    raw = REEL / "video60.mp4"
    cmd = [
        "ffmpeg", "-loglevel", "error", "-y",
        "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "png", "-i", "-",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "medium",
        "-r", str(FPS), str(raw),
    ]
    with sync_playwright() as p:
        b, page = launch_page(p)
        proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        assert proc.stdin is not None
        for i in range(nframes):
            t = i / FPS
            proc.stdin.write(frame_png(page, t))
            if i % 60 == 0:
                print(f"frame {i}/{nframes} t={t:.2f}", flush=True)
        proc.stdin.close()
        rc = proc.wait()
        b.close()
    if rc != 0:
        raise SystemExit(f"ffmpeg video rc {rc}")

    vid30 = REEL / "video30.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-i", str(raw),
        "-vf", "tmix=frames=2:weights=1 1,fps=30",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "medium",
        str(vid30),
    ], check=True)

    audio = REEL / "audio-loud.m4a"
    loudnorm_audio(AUDIO_SRC, audio, DURATION, AUDIO_IN)

    final = OUT / f"{DATE}-release-desk-en.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-v", "error",
        "-i", str(vid30), "-i", str(audio),
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
        "-shortest", "-movflags", "+faststart",
        str(final),
    ], check=True)
    print("final", final, final.stat().st_size, flush=True)

    story = OUT / f"{DATE}-release-desk-en-story.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-i", str(final),
        "-c:v", "libx264", "-pix_fmt", "yuv420p",
        "-b:v", "5M", "-maxrate", "6M", "-bufsize", "10M", "-g", "30",
        "-c:a", "aac", "-b:a", "128k", "-ar", "44100",
        "-movflags", "+faststart",
        str(story),
    ], check=True)
    print("story", story, story.stat().st_size, flush=True)

    # cover: title beat
    with sync_playwright() as p:
        b, page = launch_page(p)
        cover_t = B[1] + 0.8
        from PIL import Image
        import io
        im = Image.open(io.BytesIO(frame_png(page, cover_t))).convert("RGB")
        cover_path = OUT / f"{DATE}-release-desk-en-cover.jpg"
        im.save(cover_path, quality=93, subsampling=0)
        qdir = REEL / "qc-frames"
        qdir.mkdir(exist_ok=True)
        for t in [0.20, 0.80, 3.40, 7.20, 12.60, 17.40, 21.90, 23.80]:
            Image.open(io.BytesIO(frame_png(page, t))).convert("RGB").save(qdir / f"t{t:.2f}.jpg", quality=92)
            print("qc", t, flush=True)
        b.close()
        print("cover", cover_path, flush=True)


if __name__ == "__main__":
    REEL.mkdir(parents=True, exist_ok=True)
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    times = [0.12, 0.32, 1.20, 3.40, 7.20, 12.60, 17.40, 21.90, 23.80]
    if mode == "preview":
        render_preview(times, REEL / "preview")
    elif mode == "full":
        render_full()
    else:
        raise SystemExit("usage: preview|full")
