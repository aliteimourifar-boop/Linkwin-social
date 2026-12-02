"""LinkWin Reel, 2 Dec 2026 — Three cut-offs that miss the ship.

CREATIVE BRIEF
Art direction: "Sail Board" — a dark split-flap departure board, like a
  terminal Solari display. Each letter lives on its own tile and flips
  into place on the beat. Not a paper folio, mint dial, glass card,
  Persian geometry, certificate, or drone shot.
Palette: board #0C0D10, tile #18191D, cream #EDE6D2, amber #E8A12A, steel #8B8D93.
Fonts: Big Shoulders 800 (flap letters) + Sora 500/600 (labels and tip).
Animation: split-flap 3D-style scale flips, staggered cascade, cubic ease-in-out.
  60 fps rendered, then 30 fps with 2-frame tmix blur.
Transitions: typographic flap reveals; amber-veil into a matching end card.
Music: Eugenio Mininni, "Focus on Yourself" (electronica, ~114.84 BPM),
  Mixkit Stock Music Free License, Logic Pro X 2018 / Mixkit publish 28 Jan 2020.
  https://assets.mixkit.co/music/568/568.mp3
  Licence: https://mixkit.co/license/#musicFree (social-media video + commercial).
Structure: hook -> title -> CY / SI / VGM rows -> tip -> end card, cuts on bars.
Imagery: none. SOLAS VGM fact from IMO (in force 1 Jul 2016).
PRC compliance: commercial shipping education; no politics, maps, flags,
  sanctions or territorial issues.
"""
from __future__ import annotations

import math, os, random, subprocess, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
DATE = "2026-12-02"
OUT = ROOT / "posts" / DATE
REEL = OUT / "reel"
AUDIO_SRC = OUT / "audio" / "focus-on-yourself-mininni.mp3"
W, H = 1080, 1920
FPS = 60
SEED = 20261202

BOARD = (12, 13, 16, 255)
TILE_HI = (34, 35, 42, 255)
TILE_LO = (16, 17, 20, 255)
CREAM = (237, 230, 210, 255)
AMBER = (232, 161, 42, 255)
STEEL = (139, 141, 147, 255)

FONT_FLAP = str(ROOT / "fonts/big-shoulders/BigShoulders-800.ttf")
FONT_UI = str(ROOT / "fonts/sora/Sora-600.ttf")
FONT_UI_R = str(ROOT / "fonts/sora/Sora-500.ttf")

BAR = 60.0 / 114.84 * 4
T0 = 0.940
HOOK_T = T0 + 0 * BAR
TITLE_T = T0 + 1 * BAR
CY_T = T0 + 2 * BAR
SI_T = T0 + 4 * BAR
VGM_T = T0 + 6 * BAR
TIP_T = T0 + 8 * BAR
END_T = T0 + 10 * BAR
END = T0 + 11 * BAR

# Longest flap line is 17 chars. tw=50, gap=5 => 930 px, 75 px side margins.
TW, TH, GAP = 48, 68, 5
TW2, TH2 = 48, 68
FLIP_DUR = 0.18
STAGGER = 0.026


def ease_in_out(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 3 * t * t - 2 * t * t * t


def tint_rgba(im: Image.Image, color) -> Image.Image:
    r, g, b = color[:3]
    a = im.split()[-1]
    layer = Image.new("RGBA", im.size, (r, g, b, 255))
    layer.putalpha(a)
    return layer


def load_marks():
    seal = Image.open(REEL / "linkwin-seal.png").convert("RGBA")
    cn = Image.open(REEL / "linkwin-wordmark-cn.png").convert("RGBA")
    en = Image.open(REEL / "linkwin-wordmark-en.png").convert("RGBA")
    return tint_rgba(seal, AMBER), tint_rgba(cn, CREAM), tint_rgba(en, CREAM)


def make_board_bg() -> Image.Image:
    img = Image.new("RGBA", (W, H), BOARD)
    px = img.load()
    for y in range(0, H, 6):
        for x in range(W):
            r, g, b, a = px[x, y]
            px[x, y] = (min(255, r + 4), min(255, g + 4), min(255, b + 4), a)
    arr = np.array(img, dtype=np.float32)
    yy, xx = np.ogrid[:H, :W]
    rad = np.sqrt(((xx - W / 2) / (W * 0.72)) ** 2 + ((yy - H / 2) / (H * 0.72)) ** 2)
    fade = np.clip(1.0 - np.maximum(rad - 0.55, 0) * 0.55, 0.72, 1.0)
    arr[..., :3] *= fade[..., None]
    return Image.fromarray(arr.astype(np.uint8), "RGBA")


def glyph_tile(ch: str, font: ImageFont.FreeTypeFont, tw, th, fg) -> Image.Image:
    tile = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    d = ImageDraw.Draw(tile)
    mid = th // 2
    d.rounded_rectangle((0, 0, tw - 1, mid), radius=2, fill=TILE_HI)
    d.rounded_rectangle((0, mid - 1, tw - 1, th - 1), radius=2, fill=TILE_LO)
    d.line((2, mid, tw - 3, mid), fill=(8, 8, 10, 255), width=1)
    if ch and ch != " ":
        bbox = font.getbbox(ch)
        gw, gh = bbox[2] - bbox[0], bbox[3] - bbox[1]
        x = (tw - gw) // 2 - bbox[0]
        y = (th - gh) // 2 - bbox[1] - 1
        d.text((x, y), ch, font=font, fill=fg)
    return tile


def flip_tile(current: Image.Image, target: Image.Image, phase: float) -> Image.Image:
    tw, th = current.size
    if phase <= 0:
        return current
    if phase >= 1:
        return target
    p = ease_in_out(phase)
    if p < 0.5:
        src = current
        scale = math.cos(p * math.pi)
    else:
        src = target
        scale = math.cos((1.0 - p) * math.pi)
    scale = max(0.04, abs(scale))
    new_h = max(2, int(th * scale))
    resized = src.resize((tw, new_h), Image.Resampling.BICUBIC)
    canvas = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    y = (th - new_h) // 2
    canvas.paste(resized, (0, y), resized)
    if scale < 0.35:
        d = ImageDraw.Draw(canvas)
        alpha = int(200 * (1 - scale / 0.35))
        d.rectangle((0, y, tw - 1, y + new_h - 1), outline=AMBER[:3] + (alpha,))
    return canvas


class TileCache:
    def __init__(self, font, tw, th, fg):
        self.font = font
        self.tw, self.th, self.fg = tw, th, fg
        self.cache = {}
        for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789-/?!.': ":
            self.cache[ch] = glyph_tile(ch, font, tw, th, fg)

    def get(self, ch: str) -> Image.Image:
        ch = ch.upper() if ch.isalpha() else ch
        if ch not in self.cache:
            self.cache[ch] = glyph_tile(ch, self.font, self.tw, self.th, self.fg)
        return self.cache[ch]


def paste_line(canvas, cache: TileCache, text: str, y: int, t: float, t_start: float,
               prev: str | None = None, fg_cache: TileCache | None = None):
    text = text.upper()
    if prev is None:
        prev = " " * len(text)
    prev = (prev.upper() + " " * len(text))[:len(text)]
    tw, gap = cache.tw, GAP
    total = len(text) * tw + (len(text) - 1) * gap
    x0 = (W - total) // 2
    assert 40 <= x0 <= W - 40 - tw, f"line overflow {text!r} width={total}"
    rng = random.Random(SEED + int(y) + len(text))
    tgt_cache = fg_cache or cache
    for i, ch in enumerate(text):
        start = t_start + i * STAGGER
        phase = (t - start) / FLIP_DUR
        cur = cache.get(prev[i])
        tgt = tgt_cache.get(ch)
        if t < start:
            tile = cur
        elif phase >= 1:
            tile = tgt
        else:
            if 0.35 < phase < 0.65:
                tgt = tgt_cache.get(rng.choice("ABCDEFGHKLMNPRSTUWXYZ"))
            tile = flip_tile(cur, tgt, phase)
        canvas.paste(tile, (x0 + i * (tw + gap), y), tile)


def paste_row(canvas, cache_cream, cache_amb, code: str, label: str, y: int, t: float, t0: float):
    letters = list(code.strip().ljust(3)) + [" "] + list(label.upper())
    tw, gap = cache_cream.tw, GAP
    n = len(letters)
    total = n * tw + (n - 1) * gap
    x0 = (W - total) // 2
    assert 40 <= x0, f"row overflow {code} {label} width={total}"
    rng = random.Random(SEED + y)
    for i, ch in enumerate(letters):
        start = t0 + i * STAGGER
        phase = (t - start) / FLIP_DUR
        src_cache = cache_amb if i < 3 else cache_cream
        cur = cache_cream.get(" ")
        tgt = src_cache.get(ch if ch != " " else " ")
        if t < start:
            tile = cur
        elif phase >= 1:
            tile = tgt
        else:
            if 0.35 < phase < 0.65:
                tgt = src_cache.get(rng.choice("ABCDEFGHKLMNPRSTUWXYZ"))
            tile = flip_tile(cur, tgt, phase)
        canvas.paste(tile, (x0 + i * (tw + gap), y), tile)


def draw_kicker(draw, font, text, y, color=STEEL):
    bbox = font.getbbox(text)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw) // 2 - bbox[0], y), text, font=font, fill=color)


def draw_rule(draw, y, color=STEEL, width=640, thick=1, alpha=140):
    x0 = (W - width) // 2
    draw.rectangle((x0, y, x0 + width, y + thick), fill=color[:3] + (alpha,))


def scale_mark(im: Image.Image, h: int) -> Image.Image:
    w = int(im.width * (h / im.height))
    return im.resize((w, h), Image.Resampling.LANCZOS)


def compose_signature(seal, cn, en, h=64):
    s = scale_mark(seal, h)
    c = scale_mark(cn, int(h * 0.42))
    e = scale_mark(en, int(h * 0.26))
    gap = 16
    rule_w = 2
    width = s.width + gap + rule_w + gap + max(c.width, e.width)
    height = max(s.height, c.height + 6 + e.height)
    im = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    im.paste(s, (0, (height - s.height) // 2), s)
    d = ImageDraw.Draw(im)
    rx = s.width + gap
    d.rectangle((rx, 4, rx + rule_w - 1, height - 4), fill=CREAM[:3] + (160,))
    wx = rx + rule_w + gap
    words_h = c.height + 6 + e.height
    wy = (height - words_h) // 2
    im.paste(c, (wx, wy), c)
    im.paste(e, (wx, wy + c.height + 6), e)
    return im


def centered_text(draw, font, text, y, fill):
    bbox = font.getbbox(text)
    tw = bbox[2] - bbox[0]
    draw.text(((W - tw) // 2 - bbox[0], y), text, font=font, fill=fill)


def frame_image(t: float, bg, caches, marks, fonts) -> Image.Image:
    cache, cache_amb = caches
    seal, cn, en = marks
    ui, ui_s = fonts
    img = bg.copy()
    d = ImageDraw.Draw(img)

    draw_kicker(d, ui, "LINKWIN  ·  SAILING BOARD", 250, STEEL)
    draw_rule(d, 292)

    # Board block sits in the vertical safe zone (below 220, above 1600)
    y_hook1 = 420
    y_hook2 = y_hook1 + TH + 8
    y_title = y_hook2 + TH + 28
    y_row0 = 860
    row_step = TH2 + 28
    y_note = y_row0 + 3 * row_step + 8

    show_board = t < TIP_T

    if show_board or t < TIP_T + 0.4:
        # during the first 0.4s of the tip, flip existing lines to blanks? we simply hide after TIP_T
        if t < TIP_T:
            if t >= 0.12:
                paste_line(img, cache, "CARGO CAN BE READY", y_hook1, t, 0.12)
            if t >= HOOK_T - 0.04:
                paste_line(img, cache, "AND MISS THE SHIP", y_hook2, t, HOOK_T, fg_cache=cache_amb)
            if t >= TITLE_T:
                paste_line(img, cache, "THREE CUT-OFFS", y_title, t, TITLE_T, fg_cache=cache_amb)
            if t >= CY_T:
                paste_row(img, cache, cache_amb, "CY", "YARD", y_row0, t, CY_T)
            if t >= SI_T:
                paste_row(img, cache, cache_amb, "SI", "DOCS", y_row0 + row_step, t, SI_T)
            if t >= VGM_T:
                paste_row(img, cache, cache_amb, "VGM", "MASS", y_row0 + 2 * row_step, t, VGM_T)

            notes = [
                (CY_T + 0.7, "Cargo has to be in the terminal before this time."),
                (SI_T + 0.7, "The carrier needs the shipping instructions in."),
                (VGM_T + 0.7, "No verified weight, no load.  SOLAS, since 1 July 2016."),
            ]
            shown = None
            for ts, text in notes:
                if t >= ts:
                    shown = text
            if shown:
                centered_text(d, ui_s, shown, y_note, STEEL)

    if TIP_T <= t < END_T:
        paste_line(img, cache, "ASK FOR ALL THREE", 700, t, TIP_T)
        paste_line(img, cache, "NOT JUST THE ETD", 700 + TH + 10, t, TIP_T + 0.22, fg_cache=cache_amb)
        centered_text(d, ui_s, "Yard, documents and VGM cut-offs are set by the carrier and terminal.",
                      700 + 2 * (TH + 10) + 36, STEEL)

    if t >= END_T:
        veil = Image.new("RGBA", (W, H), (12, 13, 16, 0))
        p = ease_in_out(min(1.0, (t - END_T) / 0.40))
        veil.putalpha(int(230 * p))
        img = Image.alpha_composite(img, veil)
        paste_line(img, cache, "LINKWINCO.COM", 820, t, END_T, fg_cache=cache_amb)
        sig = compose_signature(seal, cn, en, h=72)
        sx = (W - sig.width) // 2
        sy = 820 + TH + 64
        if p > 0.35:
            sp = ease_in_out((p - 0.35) / 0.65)
            s2 = sig.copy()
            a = s2.split()[-1].point(lambda x: int(x * sp))
            s2.putalpha(a)
            img.paste(s2, (sx, sy), s2)

    return img.convert("RGB")


def prepare():
    REEL.mkdir(parents=True, exist_ok=True)
    font = ImageFont.truetype(FONT_FLAP, 52)
    cache = TileCache(font, TW, TH, CREAM)
    cache_amb = TileCache(font, TW, TH, AMBER)
    ui = ImageFont.truetype(FONT_UI, 26)
    ui_s = ImageFont.truetype(FONT_UI_R, 24)
    return make_board_bg(), (cache, cache_amb), load_marks(), (ui, ui_s)


def render_preview(times, dest_dir: Path):
    bg, caches, marks, fonts = prepare()
    dest_dir.mkdir(parents=True, exist_ok=True)
    for t in times:
        im = frame_image(t, bg, caches, marks, fonts)
        p = dest_dir / f"preview-{t:.2f}s.jpg"
        im.save(p, quality=92, subsampling=0)
        print("wrote", p, im.size)


def loudnorm_audio(src: Path, dest: Path, duration: float):
    meas = REEL / "loudnorm-meas.json"
    fade_out_start = max(0.0, duration - 1.6)
    cmd1 = [
        "ffmpeg", "-y", "-v", "error", "-i", str(src),
        "-t", f"{duration:.3f}",
        "-af", f"afade=t=in:st=0:d=0.30,afade=t=out:st={fade_out_start:.3f}:d=1.6,loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json",
        "-f", "null", "-",
    ]
    p = subprocess.run(cmd1, capture_output=True, text=True)
    # loudnorm json is on stderr
    text = p.stderr
    i = text.rfind("{")
    j = text.rfind("}")
    if i == -1:
        raise SystemExit(f"loudnorm meas failed: {p.stderr[-2000:]}")
    import json
    meas_txt = text[i:j+1]
    meas.write_text(meas_txt)
    m = json.loads(meas_txt)
    af = (
        f"afade=t=in:st=0:d=0.30,afade=t=out:st={fade_out_start:.3f}:d=1.6,"
        f"loudnorm=I=-14:TP=-1.0:LRA=11:"
        f"measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
        f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:"
        f"offset={m['target_offset']}:linear=true"
    )
    cmd2 = [
        "ffmpeg", "-y", "-v", "error", "-i", str(src),
        "-t", f"{duration:.3f}", "-af", af,
        "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
        str(dest),
    ]
    subprocess.run(cmd2, check=True)
    print("audio", dest, meas_txt.replace("\\n", " "))


def render_full():
    bg, caches, marks, fonts = prepare()
    duration = END
    nframes = int(round(duration * FPS))
    raw = REEL / "video60.mp4"
    cmd = [
        "ffmpeg", "-loglevel", "error", "-y",
        "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "png", "-i", "-",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "medium",
        "-r", str(FPS), str(raw),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    assert proc.stdin is not None
    for i in range(nframes):
        t = i / FPS
        im = frame_image(t, bg, caches, marks, fonts)
        im.save(proc.stdin, format="PNG")
        if i % 60 == 0:
            print(f"frame {i}/{nframes} t={t:.2f}", flush=True)
    proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        raise SystemExit(f"ffmpeg video rc {rc}")

    # 60 -> 30 with 2-frame tmix
    vid30 = REEL / "video30.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-i", str(raw),
        "-vf", "tmix=frames=2:weights=1 1,fps=30",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "16", "-preset", "medium",
        str(vid30),
    ], check=True)

    audio = REEL / "audio-loud.m4a"
    loudnorm_audio(AUDIO_SRC, audio, duration)

    final = OUT / f"{DATE}-three-cutoffs-en.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-v", "error",
        "-i", str(vid30), "-i", str(audio),
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
        "-shortest", "-movflags", "+faststart",
        str(final),
    ], check=True)
    print("final", final, final.stat().st_size)

    story = OUT / f"{DATE}-three-cutoffs-en-story.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-i", str(final),
        "-c:v", "libx264", "-pix_fmt", "yuv420p",
        "-b:v", "5M", "-maxrate", "6M", "-bufsize", "10M", "-g", "30",
        "-c:a", "aac", "-b:a", "128k", "-ar", "44100",
        "-movflags", "+faststart",
        str(story),
    ], check=True)
    print("story", story, story.stat().st_size)

    # cover: title moment
    cover_t = TITLE_T + 1.2
    cover = frame_image(cover_t, bg, caches, marks, fonts)
    cover_path = OUT / f"{DATE}-three-cutoffs-en-cover.jpg"
    cover.save(cover_path, quality=93, subsampling=0)
    print("cover", cover_path)

    # QC frames
    qdir = REEL / "qc-frames"
    qdir.mkdir(exist_ok=True)
    for t in [0.4, 1.5, 3.6, 6.2, 10.5, 14.8, 18.4, 22.5]:
        frame_image(t, bg, caches, marks, fonts).save(qdir / f"t{t:.2f}.jpg", quality=92)
        print("qc", t)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    if mode == "preview":
        render_preview([0.3, 1.5, 3.6, 6.2, 10.5, 14.8, 18.4, 22.5], REEL / "preview")
    elif mode == "full":
        render_full()
    else:
        raise SystemExit("usage: preview|full")
