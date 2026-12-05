#!/usr/bin/env python3
"""LinkWin daily Reel, 5 Dec 2026 — FCL vs LCL.

CREATIVE BRIEF
Art direction: "Harbour Wayfinding" — port / terminal signage on graphite,
  condensed route-type, a signal-yellow safety stripe and bar wipes,
  drawn container pictograms (not photographs). Bright industrial wayfinding,
  not a dry-dock plate, split-flap board, drone shot, paper folio, Persian
  geometry or mint dial.
Palette: graphite #12141A, signal yellow #F5C400, ice #F3F0E8, mute #9AA0A6,
  mid #2A2E36. Seal red only on the official seal if used at the end; here the
  seal is tinted yellow and wordmarks ice, to match the signage system.
Fonts: Barlow Condensed ExtraBold/Bold (display) + DM Sans Medium (labels).
Animation: cubic ease-out sign slides, yellow bar wipes, spring pictogram
  pops, hairline arrow draws. Rendered 60 fps then 30 fps with 2-frame tmix.
Transitions: yellow wipe, typographic sign slide, pictogram spring, pull-back
  end card. Cuts on bar lines of the track (~4.09 s).
Music: Andrew Ev, "Vastness" (ambient, ~58.73 BPM), Mixkit Stock Music Free
  License, https://assets.mixkit.co/music/184/184.mp3 — different artist,
  genre and tempo from the last 7 (not underscore 123, electronica 115,
  trailer orchestral 133, cinematic western 81, funk/electro-jazz 100,
  lo-fi 90). Segment from the first clear pulse at 16.834 s.
Structure: hook → title → FCL → LCL → twist → tip → end card.
Imagery: original wayfinding graphics only (no stock photo, no AI image).
Facts: Maersk, "FCL vs LCL shipping", updated 8 May 2025; Maersk CFS/CY
  explainer, 2 Jul 2024; MSC LCL guide, 13 Aug 2025.
"""
from __future__ import annotations

import json, math, os, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parents[1]
DATE = "2026-12-05"
OUT = ROOT / "posts" / DATE
REEL = OUT / "reel"
AUDIO_SRC = OUT / "audio" / "vastness.mp3"
FONT_X = str(ROOT / "fonts/barlow-condensed/BarlowCondensed-ExtraBold.ttf")
FONT_B = str(ROOT / "fonts/barlow-condensed/BarlowCondensed-Bold.ttf")
FONT_S = str(ROOT / "fonts/barlow-condensed/BarlowCondensed-SemiBold.ttf")
FONT_M = str(ROOT / "fonts/dm-sans/DMSans-Medium.ttf")

W, H = 1080, 1920
FPS = 60
BPM = 58.73
BAR = 4 * 60.0 / BPM  # 4.0865 s
AUDIO_IN = 16.834
N_BARS = 6
END = N_BARS * BAR  # 24.519 s
B = [i * BAR for i in range(N_BARS + 2)]

GRAPHITE = (18, 20, 26, 255)
YELLOW = (245, 196, 0, 255)
ICE = (243, 240, 232, 255)
MUTE = (154, 160, 166, 255)
MID = (42, 46, 54, 255)
Y0, Y1 = 250, 1600  # safe text band
LEFT = 72  # yellow safety stripe sits at x=0..28


def ease_out_cubic(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def ease_in_out(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 3 * t * t - 2 * t * t * t


def spring(t: float) -> float:
    t = max(0.0, min(1.0, t))
    return 1 - math.exp(-7 * t) * math.cos(3.5 * math.pi * t)


def fade(t, start, dur):
    if dur <= 0:
        return 1.0 if t >= start else 0.0
    return max(0.0, min(1.0, (t - start) / dur))


def font(path, size):
    return ImageFont.truetype(path, size)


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
    return tint_rgba(seal, YELLOW), tint_rgba(cn, ICE), tint_rgba(en, ICE)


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
    ImageDraw.Draw(canvas).rectangle((rx, 4, rx + rule, htot - 4), fill=ICE[:3] + (180,))
    tx = rx + rule + gap
    y0 = (htot - (cn_im.height + 6 + en_im.height)) // 2
    canvas.paste(cn_im, (tx, y0), cn_im)
    canvas.paste(en_im, (tx, y0 + cn_im.height + 6), en_im)
    return canvas


def draw_text(d, xy, text, f, fill, anchor="lt"):
    d.text(xy, text, font=f, fill=fill, anchor=anchor)


def wrap_width(text, f):
    bb = f.getbbox(text)
    return bb[2] - bb[0]


def draw_stripe(base, a=255):
    d = ImageDraw.Draw(base)
    d.rectangle((0, 0, 28, H), fill=YELLOW[:3] + (a,))


def yellow_wipe(base, t, t0, dur=0.38):
    """A signal-yellow bar sweeping left to right at a cut."""
    p = fade(t, t0, dur)
    if p <= 0 or p >= 1:
        return
    d = ImageDraw.Draw(base)
    x = int(-80 + p * (W + 160))
    d.rectangle((x, 0, x + 80, H), fill=YELLOW)


def slide_y(t, t0, dur=0.55, dist=90):
    p = ease_out_cubic(fade(t, t0, dur))
    return int((1 - p) * dist), p


def draw_container(d, box, fill_blocks, outline=YELLOW, width=6, alpha_blocks=255):
    x, y, w, h = box
    # hull
    d.rounded_rectangle((x, y, x + w, y + h), radius=10, outline=outline, width=width)
    # corrugation lines
    for i in range(1, 6):
        xx = x + int(i * w / 6)
        d.line((xx, y + 8, xx, y + h - 8), fill=outline[:3] + (90,), width=2)
    # door end
    d.rectangle((x + w - 18, y + 10, x + w - 6, y + h - 10), outline=outline, width=2)
    for i, (fx, fy, fw, fh, col) in enumerate(fill_blocks):
        d.rounded_rectangle(
            (x + fx, y + fy, x + fx + fw, y + fy + fh),
            radius=4, fill=col[:3] + (alpha_blocks,),
        )


def fcl_blocks(w, h):
    return [(16, 16, w - 40, h - 32, (78, 60, 6, 255))]


def lcl_blocks(w, h):
    return [
        (16, 16, int(w * 0.38), int(h * 0.42), YELLOW),
        (16 + int(w * 0.42), 16, int(w * 0.32), int(h * 0.28), ICE),
        (16, 16 + int(h * 0.50), int(w * 0.28), int(h * 0.32), MUTE),
        (16 + int(w * 0.34), 16 + int(h * 0.42), int(w * 0.40), int(h * 0.40), YELLOW),
    ]


def scene(t):
    if t < B[1]:
        return "hook"
    if t < B[2]:
        return "title"
    if t < B[3]:
        return "fcl"
    if t < B[4]:
        return "lcl"
    if t < B[5]:
        return "twist"
    if t < B[5] + 2.05:
        return "tip"
    return "end"


def frame_image(t, marks):
    img = Image.new("RGBA", (W, H), GRAPHITE)
    d = ImageDraw.Draw(img)
    draw_stripe(img)
    sc = scene(t)

    f_hero = font(FONT_X, 148)
    f_hero2 = font(FONT_X, 120)
    f_disp = font(FONT_X, 168)
    f_sub = font(FONT_B, 54)
    f_body = font(FONT_M, 40)
    f_kicker = font(FONT_B, 32)
    f_small = font(FONT_M, 28)
    f_url = font(FONT_B, 64)

    def kicker(text, y=280, t0=None, col=YELLOW):
        t0 = t0 if t0 is not None else t
        dy, a = slide_y(t, t0, 0.4, 40)
        if a <= 0:
            return
        fill = col[:3] + (int(255 * a),)
        d.text((72, y + dy), text, font=f_kicker, fill=fill)

    if sc == "hook":
        dy, a = slide_y(t, 0.0, 0.6, 70)
        fill = ICE[:3] + (int(255 * a),)
        y = 520 + dy
        d.text((72, y), "A SHARED BOX", font=f_hero2, fill=fill)
        d.text((72, y + 130), "ISN'T ALWAYS", font=f_hero2, fill=fill)
        yfill = YELLOW[:3] + (int(255 * a),)
        d.text((72, y + 260), "CHEAPER.", font=f_hero, fill=yfill)

    elif sc == "title":
        yellow_wipe(img, t, B[1], 0.32)
        dy, a = slide_y(t, B[1] + 0.08, 0.55, 80)
        fill = ICE[:3] + (int(255 * a),)
        yf = YELLOW[:3] + (int(255 * a),)
        kicker("OCEAN FREIGHT", 300, B[1] + 0.08)
        d.text((72, 420 + dy), "FCL", font=f_disp, fill=yf)
        d.text((72, 590 + dy), "vs", font=f_sub, fill=MUTE[:3] + (int(200 * a),))
        d.text((72, 660 + dy), "LCL", font=f_disp, fill=fill)
        d.text((72, 900 + dy), "Full container,", font=f_sub, fill=fill)
        d.text((72, 965 + dy), "or a share?", font=f_sub, fill=fill)

    elif sc in ("fcl", "lcl"):
        t0 = B[2] if sc == "fcl" else B[3]
        yellow_wipe(img, t, t0, 0.32)
        dy, a = slide_y(t, t0 + 0.06, 0.5, 70)
        fill = ICE[:3] + (int(255 * a),)
        yf = YELLOW[:3] + (int(255 * a),)
        code = "FCL" if sc == "fcl" else "LCL"
        full = "FULL CONTAINER LOAD" if sc == "fcl" else "LESS THAN CONTAINER LOAD"
        kicker(full, 280, t0 + 0.06)
        d.text((72, 360 + dy), code, font=f_disp, fill=yf)
        if sc == "fcl":
            lines = [
                "You book the whole container.",
                "One shipper. Sealed from",
                "origin to destination.",
                "A flat rate for the box —",
                "even if it isn't full.",
            ]
        else:
            lines = [
                "You share the box.",
                "Many shippers. You pay",
                "by the cubic metre.",
                "Cargo is packed and",
                "unpacked at a CFS.",
            ]
        yy = 560 + dy
        for line in lines:
            d.text((72, yy), line, font=f_sub, fill=fill)
            yy += 70
        # pictogram
        sp = spring(fade(t, t0 + 0.2, 0.7))
        box_w, box_h = 520, 280
        bx = 72
        by = 1180 + int((1 - sp) * 40)
        blocks = fcl_blocks(box_w, box_h) if sc == "fcl" else lcl_blocks(box_w, box_h)
        if sp > 0:
            overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            od = ImageDraw.Draw(overlay)
            draw_container(od, (bx, by, box_w, box_h), blocks, width=6,
                           alpha_blocks=int(220 * sp))
            img.alpha_composite(overlay)

    elif sc == "twist":
        yellow_wipe(img, t, B[4], 0.32)
        dy, a = slide_y(t, B[4] + 0.06, 0.5, 70)
        fill = ICE[:3] + (int(255 * a),)
        yf = YELLOW[:3] + (int(255 * a),)
        kicker("THE CATCH", 300, B[4] + 0.06)
        d.text((72, 400 + dy), "LCL CAN", font=f_hero2, fill=yf)
        d.text((72, 530 + dy), "ADD DAYS.", font=f_hero2, fill=fill)
        body = [
            "More handling than a",
            "sealed FCL — and a hold",
            "if someone else's cargo",
            "is delayed at customs.",
        ]
        yy = 760 + dy
        for line in body:
            d.text((72, yy), line, font=f_sub, fill=fill)
            yy += 72

    elif sc == "tip":
        yellow_wipe(img, t, B[5], 0.32)
        dy, a = slide_y(t, B[5] + 0.06, 0.5, 70)
        fill = ICE[:3] + (int(255 * a),)
        yf = YELLOW[:3] + (int(255 * a),)
        kicker("TIP", 300, B[5] + 0.06)
        d.text((72, 400 + dy), "FROM ABOUT", font=f_hero2, fill=fill)
        d.text((72, 530 + dy), "15 CBM,", font=f_hero, fill=yf)
        d.text((72, 700 + dy), "PRICE AN FCL TOO.", font=f_hero2, fill=fill)
        d.text((72, 900 + dy), "A shared box is not always", font=f_sub, fill=fill)
        d.text((72, 970 + dy), "the cheaper door.", font=f_sub, fill=fill)
        d.text((72, 1120 + dy), "Maersk, May 2025", font=f_small, fill=MUTE[:3] + (int(220 * a),))

    else:
        # end card — yellow field rising from the bottom, then graphite sign
        t0 = B[5] + 2.05
        p = ease_in_out(fade(t, t0, 0.55))
        # pull-back: a yellow panel covers, then recedes to a refined end card
        panel = Image.new("RGBA", (W, H), YELLOW)
        top = int((1 - p) * H)
        if p < 1:
            img.paste(panel, (0, top))
        # final card on graphite (already the base), content fades in
        a = ease_out_cubic(fade(t, t0 + 0.25, 0.55))
        if a > 0:
            kicker("LINKWIN TRADING", 520, t0 + 0.25, YELLOW[:3] + (int(255 * a),))
            d.text((72, 620), "Your cargo,", font=f_hero2, fill=ICE[:3] + (int(255 * a),))
            d.text((72, 750), "the right box.", font=f_hero2, fill=ICE[:3] + (int(255 * a),))
            d.text((72, 980), "linkwinco.com", font=f_url, fill=YELLOW[:3] + (int(255 * a),))
            seal, cn, en = marks
            sig = compose_signature(seal, cn, en, h=72)
            # fade signature
            if a < 1:
                sig = sig.copy()
                sig.putalpha(sig.split()[-1].point(lambda v: int(v * a)))
            img.alpha_composite(sig, (72, 1180))

    # constant left stripe on top of wipes (except mid-wipe yellow is fine)
    draw_stripe(img)
    return img.convert("RGB")


def render_preview(times, dest: Path):
    dest.mkdir(parents=True, exist_ok=True)
    marks = load_marks()
    for t in times:
        im = frame_image(t, marks)
        p = dest / f"preview-{t:.2f}s.jpg"
        im.save(p, quality=92, subsampling=0)
        print("wrote", p, im.size)


def loudnorm_audio(src: Path, dest: Path, duration: float, start: float):
    fade_out_start = max(0.0, duration - 1.6)
    cmd1 = [
        "ffmpeg", "-y", "-v", "info",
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
        im = frame_image(t, marks)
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

    final = OUT / f"{DATE}-fcl-lcl-en.mp4"
    subprocess.run([
        "ffmpeg", "-y", "-v", "error",
        "-i", str(vid30), "-i", str(audio),
        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100",
        "-shortest", "-movflags", "+faststart",
        str(final),
    ], check=True)
    print("final", final, final.stat().st_size)

    story = OUT / f"{DATE}-fcl-lcl-en-story.mp4"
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
    cover = frame_image(cover_t, marks)
    cover_path = OUT / f"{DATE}-fcl-lcl-en-cover.jpg"
    cover.save(cover_path, quality=93, subsampling=0)
    print("cover", cover_path)

    qdir = REEL / "qc-frames"
    qdir.mkdir(exist_ok=True)
    for t in [0.5, 2.0, 5.2, 9.0, 13.2, 17.0, 21.0, 23.4]:
        frame_image(t, marks).save(qdir / f"t{t:.2f}.jpg", quality=92)
        print("qc", t)


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "preview"
    times = [0.5, 2.0, 4.5, 6.5, 8.5, 10.5, 13.0, 15.0, 17.0, 19.0, 21.2, 23.4]
    if mode == "preview":
        render_preview(times, REEL / "preview")
    elif mode == "full":
        render_full()
    else:
        raise SystemExit("usage: preview|full")
