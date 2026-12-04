#!/usr/bin/env python3
"""LinkWin daily Reel, 4 Dec 2026 — draft survey.

CREATIVE BRIEF
Art direction: "Six Marks" — a dry-dock plate. Dark coal ground, oxide-red
  draught marks lighting on a graded bulk-carrier photograph, zinc typography,
  a rising waterline as the signature transition. Technical and typographic,
  not a split-flap board, paper folio, glass card, geometric field or drone shot.
Palette: coal #100E0C, zinc #E8E4DA, oxide #C45A2A, water #1A3340, steel #8A8580.
Fonts: Outfit 700/800 (display) + IBM Plex Sans 400/500 (labels, tip).
Animation: cubic ease-out slides, waterline wipes, spring-scale mark pops,
  Ken Burns on the ship plate, typographic cuts on the bar. Rendered 60 fps
  then 30 fps with 2-frame tmix.
Transitions: waterline wipe, stencil pop, typographic cut, pull-back end card.
Music: Lily J, "New Bass 01" (underscore, ~123 BPM), Mixkit Stock Music Free
  License, https://assets.mixkit.co/music/720/720.mp3 — different artist, genre
  and tempo from the last 7 (not electronica 115, not trailer orchestral 133,
  not cinematic western 81, not funk/electro-jazz 100, not lo-fi 90).
Structure: hook → title → six marks → displacement formula → tip → end card.
Imagery: photos/alpha-millennium-port-hedland-2012.jpg (Bahnfrend, CC BY-SA 3.0).
Facts: UK P&I Club, Carefully to Carry Consolidated Edition 2023, Chapter 16.
"""
from __future__ import annotations

import json, math, os, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

ROOT = Path(__file__).resolve().parents[1]
DATE = "2026-12-04"
OUT = ROOT / "posts" / DATE
REEL = OUT / "reel"
PHOTO = ROOT / "photos" / "alpha-millennium-port-hedland-2012.jpg"
AUDIO_SRC = OUT / "audio" / "new-bass-01.mp3"
FONT_D = str(ROOT / "fonts/outfit/Outfit-VariableFont_wght.ttf")
FONT_R = str(ROOT / "fonts/ibm-plex-sans/IBMPlexSans-Regular.ttf")
FONT_M = str(ROOT / "fonts/ibm-plex-sans/IBMPlexSans-Medium.ttf")
FONT_SB = str(ROOT / "fonts/ibm-plex-sans/IBMPlexSans-SemiBold.ttf")

W, H = 1080, 1920
FPS = 60
# New Bass 01, start at the energy lift (beat 7.221 s)
BPM = 123.046875
BAR = 4 * 60.0 / BPM  # 1.9504 s
AUDIO_IN = 7.221
N_BARS = 12
END = N_BARS * BAR  # 23.4048 s

# bar starts in the video timeline
B = [i * BAR for i in range(N_BARS + 1)]

COAL = (16, 14, 12, 255)
ZINC = (232, 228, 218, 255)
OXIDE = (196, 90, 42, 255)
WATER = (26, 51, 64, 255)
STEEL = (138, 133, 128, 255)
CREAM = ZINC

# Safe text band
Y0, Y1 = 250, 1600


def ease_out_cubic(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def ease_in_out(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 3 * t * t - 2 * t * t * t


def spring(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 1 - math.exp(-7 * t) * math.cos(3.5 * math.pi * t)


def clamp(v, a=0, b=1):
    return a if v < a else b if v > b else v


def fade(t, t0, dur):
    if dur <= 0:
        return 1.0 if t >= t0 else 0.0
    return ease_out_cubic((t - t0) / dur)


def font(path, size, weight=None):
    f = ImageFont.truetype(path, size)
    # Outfit variable: try setting wght if available
    if weight and path.endswith("Outfit-VariableFont_wght.ttf"):
        try:
            f.set_variation_by_axes([weight])
        except Exception:
            pass
    return f


def text_size(f, text):
    b = f.getbbox(text)
    return b[2] - b[0], b[3] - b[1]


def draw_centered(draw, f, text, y, fill, tracking=0):
    if tracking == 0:
        b = f.getbbox(text)
        tw, th = b[2] - b[0], b[3] - b[1]
        x = (W - tw) // 2 - b[0]
        draw.text((x, y), text, font=f, fill=fill)
        return th
    # manual tracking
    widths = []
    for ch in text:
        b = f.getbbox(ch)
        widths.append(b[2] - b[0])
    total = sum(widths) + tracking * (len(text) - 1)
    x = (W - total) // 2
    for ch, w in zip(text, widths):
        b = f.getbbox(ch)
        draw.text((x - b[0], y), ch, font=f, fill=fill)
        x += w + tracking
    b = f.getbbox("Hg")
    return b[3] - b[1]


def tint_rgba(im, color):
    r, g, b = color[:3]
    a = im.split()[-1]
    layer = Image.new("RGBA", im.size, (r, g, b, 255))
    layer.putalpha(a)
    return layer


def scale_mark(im, h):
    w = max(1, int(im.width * (h / im.height)))
    return im.resize((w, h), Image.Resampling.LANCZOS)


def load_marks():
    seal = Image.open(REEL / "linkwin-seal.png").convert("RGBA")
    cn = Image.open(REEL / "linkwin-wordmark-cn.png").convert("RGBA")
    en = Image.open(REEL / "linkwin-wordmark-en.png").convert("RGBA")
    return tint_rgba(seal, OXIDE), tint_rgba(cn, ZINC), tint_rgba(en, ZINC)


def compose_signature(seal, cn, en, h=64):
    s = scale_mark(seal, h)
    cn_h = int(h * 0.42)
    en_h = int(h * 0.32)
    cn_im = scale_mark(cn, cn_h)
    en_im = scale_mark(en, en_h)
    gap, rule = 16, 2
    w = s.width + gap + 1 + gap + max(cn_im.width, en_im.width)
    htot = max(s.height, cn_im.height + 6 + en_im.height)
    canvas = Image.new("RGBA", (w, htot), (0, 0, 0, 0))
    canvas.paste(s, (0, (htot - s.height) // 2), s)
    rx = s.width + gap
    ImageDraw.Draw(canvas).rectangle((rx, 4, rx + rule, htot - 4), fill=ZINC[:3] + (180,))
    tx = rx + rule + gap
    canvas.paste(cn_im, (tx, (htot - (cn_im.height + 6 + en_im.height)) // 2), cn_im)
    canvas.paste(en_im, (tx, (htot - (cn_im.height + 6 + en_im.height)) // 2 + cn_im.height + 6), en_im)
    return canvas


def prepare_bg():
    im = Image.open(PHOTO).convert("RGB")
    # Portrait crop on the ship (upper-middle of the frame, less beach)
    src_w, src_h = im.size
    # target 1080x1920 aspect 9:16 from the landscape photo
    target_ratio = W / H
    # tighter window on hull and water, cutting most of the beach
    crop_h = int(src_h * 0.78)
    crop_w = int(crop_h * target_ratio)
    if crop_w > src_w:
        crop_w = src_w
        crop_h = int(crop_w / target_ratio)
    cx, cy = int(src_w * 0.58), int(src_h * 0.36)
    x0 = max(0, min(src_w - crop_w, cx - crop_w // 2))
    y0 = max(0, min(src_h - crop_h, cy - crop_h // 2))
    crop = im.crop((x0, y0, x0 + crop_w, y0 + crop_h)).resize((W, H), Image.Resampling.LANCZOS)
    # grade: slightly cooler, crushed, desaturated
    crop = ImageEnhance.Color(crop).enhance(0.55)
    crop = ImageEnhance.Contrast(crop).enhance(1.12)
    crop = ImageEnhance.Brightness(crop).enhance(0.72)
    base = Image.new("RGB", (W, H))
    # multiply a cool coal wash
    wash = Image.new("RGB", (W, H), (18, 20, 24))
    base = Image.blend(crop, wash, 0.42)
    # vignette
    arr_overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(arr_overlay)
    # top and bottom safe scrims
    for i, a in enumerate(range(200, 0, -8)):
        d.rectangle((0, 0, W, 80 + i * 4), fill=(16, 14, 12, a // 3))
        d.rectangle((0, H - 80 - i * 4, W, H), fill=(16, 14, 12, a // 3))
    out = base.convert("RGBA")
    out = Image.alpha_composite(out, arr_overlay)
    return out.convert("RGBA"), crop.convert("RGBA")


def ken_burns(photo: Image.Image, t: float, t0: float, t1: float, z0=1.0, z1=1.08, dx=0, dy=-30):
    p = ease_in_out(clamp((t - t0) / max(0.001, t1 - t0)))
    z = z0 + (z1 - z0) * p
    # scale up and crop
    nw, nh = int(W * z), int(H * z)
    scaled = photo.resize((nw, nh), Image.Resampling.BICUBIC)
    x = int((nw - W) / 2 + dx * p)
    y = int((nh - H) / 2 + dy * p)
    x = max(0, min(nw - W, x))
    y = max(0, min(nh - H, y))
    return scaled.crop((x, y, x + W, y + H))


def waterline_mask(progress: float) -> Image.Image:
    """progress 0 = fully hidden from the bottom, 1 = fully revealed."""
    m = Image.new("L", (W, H), 0)
    d = ImageDraw.Draw(m)
    y = int(H * (1 - clamp(progress)))
    if y < H:
        d.rectangle((0, y, W, H), fill=255)
        # soft edge
    return m.filter(ImageFilter.GaussianBlur(radius=18))


def draw_hull_marks(canvas: Image.Image, t: float, t0: float):
    """Technical side-elevation: hairline hull, waterline, six draught ladders."""
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    a0 = fade(t, t0, 0.45)
    if a0 <= 0:
        return canvas
    # hull in the safe mid band
    x0, x1 = 110, 970
    y_deck, y_wl, y_keel = 900, 1140, 1280
    aa = int(220 * a0)
    ox = OXIDE[:3] + (aa,)
    zn = ZINC[:3] + (aa,)
    st = STEEL[:3] + (int(180 * a0),)
    # deck
    d.line((x0 + 70, y_deck, x1 - 90, y_deck), fill=zn, width=3)
    # sheer / bow (left = forward)
    d.line((x0 + 70, y_deck, x0 + 20, y_deck + 50, x0, y_wl - 20, x0 + 30, y_keel - 10, x0 + 140, y_keel), fill=zn, width=3, joint="curve")
    # bottom
    d.line((x0 + 140, y_keel, x1 - 80, y_keel - 8), fill=zn, width=3)
    # stern
    d.line((x1 - 80, y_keel - 8, x1 - 30, y_wl + 10, x1 - 50, y_deck + 20, x1 - 90, y_deck), fill=zn, width=3, joint="curve")
    # hatch rectangles on deck
    for hx in (x0 + 180, x0 + 340, x0 + 500, x0 + 660):
        d.rectangle((hx, y_deck - 22, hx + 110, y_deck), outline=st, width=2)
    # accommodation block aft
    d.rectangle((x1 - 200, y_deck - 110, x1 - 100, y_deck), outline=zn, width=2)
    d.rectangle((x1 - 188, y_deck - 150, x1 - 150, y_deck - 110), outline=st, width=2)
    # waterline
    d.line((x0 - 10, y_wl, x1 + 10, y_wl), fill=ox, width=3)
    # six ladders at FWD / MID / AFT, port (left ticks) and stbd (right ticks)
    stations = [("FWD", x0 + 150), ("MID", (x0 + x1) // 2), ("AFT", x1 - 220)]
    f_lab = font(FONT_M, 24)
    f_tiny = font(FONT_R, 18)
    for si, (name, x) in enumerate(stations):
        tt = fade(t, t0 + 0.35 + si * 0.55, 0.3)
        if tt <= 0:
            continue
        ca = int(255 * min(1, tt * 1.3))
        # vertical stem
        d.line((x, y_deck + 8, x, y_keel - 8), fill=ZINC[:3] + (ca,), width=2)
        # metric-style ticks (port left, stbd right)
        for i, yy in enumerate(range(y_deck + 20, y_keel - 8, 16)):
            w = 18 if i % 5 == 0 else 10
            d.line((x - w, yy, x, yy), fill=OXIDE[:3] + (ca,), width=2)
            d.line((x, yy, x + w, yy), fill=OXIDE[:3] + (ca,), width=2)
        # oxide dots at the waterline, both sides
        r = int(8 + 4 * spring(tt))
        d.ellipse((x - 22 - r, y_wl - r, x - 22 + r, y_wl + r), fill=OXIDE[:3] + (ca,))
        d.ellipse((x + 22 - r, y_wl - r, x + 22 + r, y_wl + r), fill=OXIDE[:3] + (ca,))
        d.ellipse((x - 22 - r, y_wl - r, x - 22 + r, y_wl + r), outline=ZINC[:3] + (ca,), width=2)
        d.ellipse((x + 22 - r, y_wl - r, x + 22 + r, y_wl + r), outline=ZINC[:3] + (ca,), width=2)
        # labels
        bbox = f_lab.getbbox(name)
        tw = bbox[2] - bbox[0]
        d.text((x - tw // 2 - bbox[0], y_deck - 48), name, font=f_lab, fill=ZINC[:3] + (ca,))
        if si == 0:
            d.text((x - 78, y_wl - 52), "P", font=f_tiny, fill=OXIDE[:3] + (ca,))
            d.text((x + 52, y_wl - 52), "S", font=f_tiny, fill=OXIDE[:3] + (ca,))
    canvas.alpha_composite(overlay)
    return canvas


def frame_image(t, bg_still, bg_photo, marks):
    # scenes
    # 0-B1 hook, B1-B3 title, B3-B7 six marks, B7-B10 formula, B10-B11 tip, B11-B12 end
    img = Image.new("RGBA", (W, H), COAL)
    # background plate with Ken Burns from title through tip
    if B[1] - 0.1 <= t < B[3] + 0.05:
        plate = ken_burns(bg_photo, t, B[1], B[3] + 0.4, z0=1.03, z1=1.08, dx=8, dy=-16)
        scrim = Image.new("RGBA", (W, H), (16, 14, 12, 165))
        plate = Image.alpha_composite(plate.convert("RGBA"), scrim)
        # fade out toward the marks section
        outp = 1 - fade(t, B[3] - 0.15, 0.5)
        if outp < 1:
            fade_layer = Image.new("RGBA", (W, H), COAL[:3] + (int(255 * (1 - outp)),))
            plate = Image.alpha_composite(plate, fade_layer)
        prog = fade(t, B[1] - 0.1, 0.7)
        if prog < 1:
            m = waterline_mask(prog)
            tmp = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            tmp.paste(plate, (0, 0))
            tmp.putalpha(m)
            img = Image.alpha_composite(img, tmp)
        else:
            img = Image.alpha_composite(img, plate)
    if t < B[1]:
        # hook: almost black, a thin rising waterline in oxide
        d0 = ImageDraw.Draw(img)
        p = fade(t, 0.05, 0.8)
        wy = int(H - 420 - 200 * p)
        d0.rectangle((0, wy, W, H), fill=WATER[:3] + (int(180 * p),))
        d0.line((0, wy, W, wy), fill=OXIDE[:3] + (int(220 * p),), width=3)

    d = ImageDraw.Draw(img)
    f_hook = font(FONT_D, 118, 800)
    f_title = font(FONT_D, 150, 800)
    f_sub = font(FONT_SB, 36)
    f_kicker = font(FONT_M, 26)
    f_body = font(FONT_R, 34)
    f_num = font(FONT_D, 86, 700)
    f_tip = font(FONT_SB, 44)
    f_small = font(FONT_R, 24)

    def appear(text, y, fnt, t0, fill=ZINC, tracking=0, dy=36):
        a = fade(t, t0, 0.4)
        if a <= 0:
            return
        off = int((1 - ease_out_cubic(a)) * dy)
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        draw_centered(ld, fnt, text, y + off, fill[:3] + (int(255 * a),), tracking=tracking)
        img.alpha_composite(layer)

    # HOOK
    if t < B[1] + 0.35:
        appear("NO SCALE", 720, f_hook, 0.12, ZINC, tracking=-2)
        appear("FOR A SHIP.", 860, f_hook, 0.45, OXIDE, tracking=-2)
        a = fade(t, 0.7, 0.4) * (1 - fade(t, B[1] - 0.15, 0.3))
        if a and t < B[1] + 0.4:
            layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            ld = ImageDraw.Draw(layer)
            draw_centered(ld, f_kicker, "BULK CARGO  ·  DRAUGHT SURVEY", 1020, STEEL[:3] + (int(230 * a),), tracking=4)
            img.alpha_composite(layer)

    # TITLE
    if B[1] - 0.1 <= t < B[3] + 0.05:
        appear("DRAFT", 560, f_title, B[1] + 0.05, ZINC, tracking=-4, dy=50)
        appear("SURVEY", 730, f_title, B[1] + 0.28, ZINC, tracking=-4, dy=50)
        appear("How bulk cargo is actually weighed", 920, f_sub, B[1] + 0.55, OXIDE, dy=24)

    # SIX MARKS
    if t >= B[3] - 0.05 and t < B[7] + 0.35:
        # section kicker
        appear("SIX MARKS, BOTH SIDES", 280, f_kicker, B[3] + 0.05, OXIDE, tracking=3, dy=16)
        appear("Forward, amidships and aft.", 330, f_sub, B[3] + 0.2, ZINC, dy=16)
        img = draw_hull_marks(img, t, B[3] + 0.15)
        # twist line toward the end of this section
        appear("Then take the double mean of means.", 1480, f_body, B[6] + 0.1, ZINC, dy=18)

    # FORMULA
    if t >= B[7] - 0.05 and t < B[10] + 0.3:
        appear("CARGO WEIGHT", 300, f_kicker, B[7] + 0.05, OXIDE, tracking=4, dy=14)
        lines = [
            ("Loaded displacement", ZINC, B[7] + 0.15),
            ("−  Light displacement", ZINC, B[7] + 0.55),
            ("−  Change in ballast,", ZINC, B[8] + 0.05),
            ("    fuel and fresh water", ZINC, B[8] + 0.15),
            ("=  The cargo", OXIDE, B[9] + 0.05),
        ]
        y = 520
        for text, col, t0 in lines:
            appear(text, y, f_num if text.startswith("=") else font(FONT_SB, 52), t0, col, dy=28)
            y += 110 if not text.startswith("    ") else 80
        appear("Correct first for trim, water density, hog and sag.", 1480, f_body, B[9] + 0.35, STEEL, dy=16)

    # TIP
    if t >= B[10] - 0.05 and t < B[11] + 0.25:
        appear("TIP", 520, f_kicker, B[10] + 0.05, OXIDE, tracking=5, dy=12)
        appear("Don't use the ship's", 640, f_tip, B[10] + 0.15, ZINC, dy=24)
        appear("remote draught gauge.", 720, f_tip, B[10] + 0.25, ZINC, dy=24)
        appear("Read the marks.", 860, f_tip, B[10] + 0.5, OXIDE, dy=24)

    # END CARD
    if t >= B[11] - 0.05:
        a = fade(t, B[11], 0.4)
        end = Image.new("RGBA", (W, H), COAL[:3] + (int(255 * min(1, a * 1.2)),))
        img = Image.alpha_composite(img, end)
        d2 = ImageDraw.Draw(img)
        appear("LINKWIN TRADING", 700, f_sub, B[11] + 0.15, ZINC, tracking=3, dy=20)
        appear("linkwinco.com", 770, f_title if False else font(FONT_D, 64, 700), B[11] + 0.28, OXIDE, dy=16)
        seal, cn, en = marks
        if a > 0.4:
            sig = compose_signature(seal, cn, en, h=72)
            x = (W - sig.width) // 2
            y = 980
            img.alpha_composite(sig, (x, y))
        appear("UK P&I  ·  Carefully to Carry, 2023", 1500, f_small, B[11] + 0.4, STEEL, dy=10)

    # thin oxide top rule after hook, brand restraint
    if t >= B[1]:
        aa = int(160 * fade(t, B[1], 0.3))
        d.rectangle((80, 236, W - 80, 238), fill=OXIDE[:3] + (aa,))

    return img.convert("RGB")


def render_preview(times, dest: Path):
    dest.mkdir(parents=True, exist_ok=True)
    bg_still, bg_photo = prepare_bg()
    marks = load_marks()
    for t in times:
        im = frame_image(t, bg_still, bg_photo, marks)
        p = dest / f"preview-{t:.2f}s.jpg"
        im.save(p, quality=92, subsampling=0)
        print("wrote", p, im.size)


def loudnorm_audio(src: Path, dest: Path, duration: float, start: float):
    fade_out_start = max(0.0, duration - 1.6)
    # trim from start, fade, measure
    cmd1 = [
        "ffmpeg", "-y", "-v", "error",
        "-ss", f"{start:.3f}", "-i", str(src),
        "-t", f"{duration:.3f}",
        "-af", f"afade=t=in:st=0:d=0.30,afade=t=out:st={fade_out_start:.3f}:d=1.6,loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json",
        "-f", "null", "-",
    ]
    p = subprocess.run(cmd1, capture_output=True, text=True)
    text = p.stderr
    i, j = text.rfind("{"), text.rfind("}")
    if i == -1:
        raise SystemExit(f"loudnorm meas failed: {p.stderr[-2000:]}")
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
    print("audio", dest, meas_txt.replace("\n", " "))


def render_full():
    bg_still, bg_photo = prepare_bg()
    marks = load_marks()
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
        im = frame_image(t, bg_still, bg_photo, marks)
        im.save(proc.stdin, format="PNG")
        if i % 60 == 0:
            print(f"frame {i}/{nframes} t={t:.2f}", flush=True)
    proc.stdin.close()
    rc = proc.wait()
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
    loudnorm_audio(AUDIO_SRC, audio, duration, AUDIO_IN)

    final = OUT / f"{DATE}-draft-survey-en.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-v", "error",
        "-i", str(vid30), "-i", str(audio),
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
        "-shortest", "-movflags", "+faststart",
        str(final),
    ], check=True)
    print("final", final, final.stat().st_size)

    story = OUT / f"{DATE}-draft-survey-en-story.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-v", "error", "-i", str(final),
        "-c:v", "libx264", "-pix_fmt", "yuv420p",
        "-b:v", "5M", "-maxrate", "6M", "-bufsize", "10M", "-g", "30",
        "-c:a", "aac", "-b:a", "128k", "-ar", "44100",
        "-movflags", "+faststart",
        str(story),
    ], check=True)
    print("story", story, story.stat().st_size)

    cover_t = B[1] + 1.0
    cover = frame_image(cover_t, bg_still, bg_photo, marks)
    cover_path = OUT / f"{DATE}-draft-survey-en-cover.jpg"
    cover.save(cover_path, quality=93, subsampling=0)
    print("cover", cover_path)

    qdir = REEL / "qc-frames"
    qdir.mkdir(exist_ok=True)
    for t in [0.4, 1.2, 3.0, 6.4, 9.5, 14.2, 17.8, 20.3, 22.4]:
        frame_image(t, bg_still, bg_photo, marks).save(qdir / f"t{t:.2f}.jpg", quality=92)
        print("qc", t)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    times = [0.4, 1.2, 2.4, 3.2, 6.2, 8.5, 11.0, 14.2, 16.8, 20.2, 22.2]
    if mode == "preview":
        render_preview(times, REEL / "preview")
    elif mode == "full":
        render_full()
    else:
        raise SystemExit("usage: preview|full")
