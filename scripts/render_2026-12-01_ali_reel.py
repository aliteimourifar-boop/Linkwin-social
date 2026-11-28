#!/usr/bin/env python3
"""Overlay renderer for Ali's 1 Dec 2026 ship Reel. Footage is composited in ffmpeg;
this script only draws typography, logo, a soft glow and a late end-card veil."""
from __future__ import annotations
import math, os, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
DURATION = 71.70
NFRAMES = 2151  # 71.7 * 30
SAFE_TOP, SAFE_BOTTOM = 220, 1600  # logo/text stay below 220 and above 1600 (bottom 320px)
LEFT = 80

# Downbeats from Deep Urban, video t=0 at music 115.9140; bar = 4 beats ≈ 1.9505 s
# Snapped to librosa beats of the source track, offset to video time:
INTRO_IN, INTRO_OUT = 1.950, 11.703
T1_IN, T1_OUT = 13.653, 19.505
T2_IN, T2_OUT = 42.911, 50.712
T3_IN, T3_OUT = 50.712, 58.200
END_IN = 64.366

FONT_IT = "/usr/share/fonts/truetype/sand-box/google/Inter Tight/InterTight-VariableFont_wght.ttf"
FONT_MONO_L = "/usr/share/fonts/truetype/sand-box/google/IBM Plex Mono/IBMPlexMono-Light.ttf"
FONT_MONO_R = "/usr/share/fonts/truetype/sand-box/google/IBM Plex Mono/IBMPlexMono-Regular.ttf"
SEAL = "/tmp/lw-assets/linkwin-seal-white.png"
WM_EN = "/tmp/lw-assets/linkwin-wordmark-en-white.png"
WM_CN = "/tmp/lw-assets/linkwin-wordmark-cn-white.png"

INK = (243, 240, 234, 255)
INK_SOFT = (243, 240, 234, 200)
SEAL_RED = (172, 62, 51, 255)  # #AC3E33, used very sparingly (hairline only)


def font(path, size, weight=None):
    f = ImageFont.truetype(path, size)
    if weight is not None and hasattr(f, "set_variation_by_axes"):
        try:
            f.set_variation_by_axes([weight])
        except Exception:
            pass
    return f


def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def ease_out(t):
    t = clamp(t)
    return 1 - (1 - t) ** 3


def ease_in_out(t):
    t = clamp(t)
    return 3 * t * t - 2 * t * t * t


def window_opacity(t, t_in, t_out, fade_in=0.55, fade_out=0.45):
    if t < t_in or t >= t_out:
        return 0.0
    if t < t_in + fade_in:
        return ease_out((t - t_in) / fade_in)
    if t > t_out - fade_out:
        return ease_in_out((t_out - t) / fade_out)
    return 1.0


def window_rise(t, t_in, fade_in=0.55, px=22):
    if t < t_in:
        return px
    if t < t_in + fade_in:
        return px * (1 - ease_out((t - t_in) / fade_in))
    return 0.0


def load_rgba(path):
    return Image.open(path).convert("RGBA")


SEAL_IM = load_rgba(SEAL)
WM_EN_IM = load_rgba(WM_EN)
WM_CN_IM = load_rgba(WM_CN)


def scaled(im, height=None, width=None):
    w, h = im.size
    if height:
        r = height / h
        return im.resize((max(1, int(w * r)), height), Image.Resampling.LANCZOS)
    r = width / w
    return im.resize((width, max(1, int(h * r))), Image.Resampling.LANCZOS)


def multiply_alpha(im, op):
    if op >= 0.999:
        return im
    out = im.copy()
    a = out.split()[-1].point(lambda p: int(p * op))
    out.putalpha(a)
    return out


def draw_text(draw, xy, text, font, fill, tracking=0, anchor="lt"):
    """Simple tracking (extra px between glyphs). anchor lt/mt/mm/lm."""
    if tracking == 0:
        draw.text(xy, text, font=font, fill=fill, anchor=anchor)
        return
    # measure
    xs = []
    x = 0
    for ch in text:
        w = draw.textlength(ch, font=font)
        xs.append((x, ch, w))
        x += w + (0 if ch == " " else tracking)
    total = x - (tracking if text and text[-1] != " " else 0)
    ax, ay = xy
    if "m" in anchor and anchor[0] == "m":
        ax -= total / 2
    if anchor[1] == "m":
        # leave y as given; caller uses baseline-ish
        pass
    for off, ch, w in xs:
        draw.text((ax + off, ay), ch, font=font, fill=fill, anchor="lt")


def text_width(draw, text, font, tracking=0):
    if tracking == 0:
        return draw.textlength(text, font=font)
    w = 0
    for i, ch in enumerate(text):
        w += draw.textlength(ch, font=font)
        if i < len(text) - 1 and ch != " ":
            w += tracking
    return w


def signature_block(seal_h=42, gap=10):
    """Horizontal seal + thin rule + stacked wordmarks, official treatment, single-tone white."""
    seal = scaled(SEAL_IM, height=seal_h)
    cn = scaled(WM_CN_IM, height=int(seal_h * 0.42))
    en = scaled(WM_EN_IM, height=int(seal_h * 0.25))
    rule_w = 1
    words_h = cn.size[1] + 6 + en.size[1]
    h = max(seal.size[1], words_h)
    w = seal.size[0] + gap + rule_w + gap + max(cn.size[0], en.size[0])
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    y_s = (h - seal.size[1]) // 2
    im.alpha_composite(seal, (0, y_s))
    # hairline rule
    d = ImageDraw.Draw(im)
    rx = seal.size[0] + gap
    d.rectangle((rx, 3, rx + rule_w - 1, h - 4), fill=(255, 255, 255, 90))
    wx = rx + rule_w + gap
    wy = (h - words_h) // 2
    im.alpha_composite(cn, (wx, wy))
    im.alpha_composite(en, (wx, wy + cn.size[1] + 6))
    return im


SIG_SIDE = signature_block(seal_h=40)
SIG_END = signature_block(seal_h=70)


def soft_glow(w, h, op, color=(255, 232, 210)):
    """Very soft warm glow in the upper sky — not a lens flare."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    # small radial on a reduced buffer, then blur and upscale
    s = 8
    sw, sh = w // s, h // s
    tmp = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
    px = tmp.load()
    cx, cy = sw * 0.28, sh * 0.16
    rx, ry = sw * 0.55, sh * 0.22
    cr, cg, cb = color
    for y in range(sh):
        for x in range(sw):
            nx = (x - cx) / rx
            ny = (y - cy) / ry
            g = math.exp(-0.5 * (nx * nx + ny * ny))
            a = int(255 * op * g)
            if a > 0:
                px[x, y] = (cr, cg, cb, a)
    tmp = tmp.resize((w, h), Image.Resampling.BILINEAR)
    return tmp.filter(ImageFilter.GaussianBlur(radius=18))


def veil(w, h, op):
    """Gentle end-card darkening from the edges/bottom, footage still visible."""
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    s = 8
    sw, sh = w // s, h // s
    tmp = Image.new("L", (sw, sh), 0)
    px = tmp.load()
    for y in range(sh):
        fy = y / (sh - 1)
        # slightly stronger at top and bottom, lighter mid (tug stays readable)
        edge = max((0.18 - fy) / 0.18, 0) * 0.35 + max((fy - 0.62) / 0.38, 0) * 0.85
        mid = 0.28
        v = mid + edge
        for x in range(sw):
            fx = x / (sw - 1)
            side = max(0.0, abs(fx - 0.5) * 2 - 0.55) / 0.45 * 0.2
            px[x, y] = int(255 * clamp(v + side))
    tmp = tmp.resize((w, h), Image.Resampling.BILINEAR).filter(ImageFilter.GaussianBlur(20))
    out = Image.new("RGBA", (w, h), (8, 10, 14, 0))
    out.putalpha(tmp.point(lambda p: int(p * op)))
    return out


# Precompute glow at a few opacities? generate per frame is expensive if done naively.
# We'll cache by quantized opacity.
_glow_cache = {}
_veil_cache = {}


def get_glow(op):
    k = round(op, 2)
    if k not in _glow_cache:
        _glow_cache[k] = soft_glow(W, H, k)
    return _glow_cache[k]


def get_veil(op):
    k = round(op, 2)
    if k not in _veil_cache:
        _veil_cache[k] = veil(W, H, k)
    return _veil_cache[k]


F_EYE = font(FONT_MONO_L, 20)
F_TITLE = font(FONT_IT, 54, weight=430)
F_TITLE2 = font(FONT_IT, 40, weight=430)
F_TITLE3 = font(FONT_IT, 52, weight=430)
F_TAG = font(FONT_MONO_R, 18)
F_URL = font(FONT_MONO_L, 24)
F_END = font(FONT_IT, 44, weight=450)


def make_frame(t: float) -> Image.Image:
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    draw = ImageDraw.Draw(im)

    # --- soft glow at title ins ---
    glow_op = 0.0
    for tin in (T1_IN, T2_IN, END_IN):
        # rise 0.4s before, peak shortly after, fade 2.2s
        if tin - 0.15 <= t <= tin + 2.4:
            if t < tin + 0.35:
                g = ease_out((t - (tin - 0.15)) / 0.50)
            else:
                g = 1 - ease_in_out((t - (tin + 0.35)) / 2.05)
            glow_op = max(glow_op, 0.16 * clamp(g))
    if glow_op > 0.01:
        im.alpha_composite(get_glow(glow_op))

    # --- end veil ---
    if t >= END_IN - 0.2:
        vop = 0.0
        if t >= END_IN:
            vop = 0.72 * ease_in_out(min(1.0, (t - END_IN) / 1.4))
        else:
            vop = 0.72 * 0.15 * ease_out((t - (END_IN - 0.2)) / 0.2)
        if vop > 0.01:
            im.alpha_composite(get_veil(vop))

    # --- side logo (left, above bottom safe zone) throughout, fade out as end card arrives ---
    logo_op = 0.58 * ease_out(clamp((t - 0.4) / 1.1))
    if t >= END_IN:
        logo_op *= 1 - ease_in_out(min(1.0, (t - END_IN) / 0.8))
    if logo_op > 0.02:
        sig = multiply_alpha(SIG_SIDE, logo_op)
        # left side, sitting in the lower water / hull area, above y=1600
        lx, ly = 56, 1510
        im.alpha_composite(sig, (lx, ly))

    def place_text_block(lines, t_in, t_out, y0, fnt, tracking=0, eyebrow=None, tag=None, fade_in=0.55, fade_out=0.45, rise=22):
        op = window_opacity(t, t_in, t_out, fade_in, fade_out)
        if op <= 0.01:
            return
        dy = window_rise(t, t_in, fade_in, rise)
        col = (INK[0], INK[1], INK[2], int(255 * op))
        y = y0 + dy
        x = LEFT
        # faint shadow for legibility on bright sky / water
        shadow = (20, 22, 24, int(90 * op))
        if eyebrow:
            # eyebrow uses mono, tighter
            ecol = (INK[0], INK[1], INK[2], int(210 * op))
            # slight less rise (parallax)
            ey = y - 36 + window_rise(t, t_in, fade_in, 12) - dy
            # shadow
            draw_text(draw, (x + 1, ey + 1), eyebrow, F_EYE, shadow, tracking=3.2)
            draw_text(draw, (x, ey), eyebrow, F_EYE, ecol, tracking=3.2)
            ew = text_width(draw, eyebrow, F_EYE, tracking=3.2)
            # hairline under eyebrow, draws in
            line_p = ease_out(clamp((t - t_in) / 0.75))
            lw = max(1, int(ew * line_p))
            ly = ey + 26
            draw.rectangle((x, ly, x + lw, ly + 1), fill=(INK[0], INK[1], INK[2], int(150 * op)))
        for i, line in enumerate(lines):
            yy = y + i * int(fnt.size * 1.18)
            draw_text(draw, (x + 1, yy + 2), line, fnt, shadow, tracking=tracking)
            draw_text(draw, (x, yy), line, fnt, col, tracking=tracking)
        if tag:
            # CHINA → WORLD style tag under the title
            ty = y + len(lines) * int(fnt.size * 1.18) + 22
            tcol = (INK[0], INK[1], INK[2], int(200 * op))
            left, right = "CHINA", "WORLD"
            lw = text_width(draw, left, F_TAG, tracking=2.4)
            rw = text_width(draw, right, F_TAG, tracking=2.4)
            draw_text(draw, (x + 1, ty + 1), left, F_TAG, shadow, tracking=2.4)
            draw_text(draw, (x, ty), left, F_TAG, tcol, tracking=2.4)
            # animated connector
            gap = 18
            x1 = x + lw + gap
            # right word position
            span = 86
            x2 = x1 + int(span * ease_out(clamp((t - t_in) / 0.9)))
            mid_y = ty + 8
            draw.rectangle((x1, mid_y, max(x1 + 1, x2), mid_y + 1), fill=(INK[0], INK[1], INK[2], int(160 * op)))
            # small arrow head once mostly drawn
            if t > t_in + 0.55:
                aop = op * ease_out(clamp((t - t_in - 0.55) / 0.3))
                draw.polygon(
                    [(x1 + span, mid_y + 1), (x1 + span - 7, mid_y - 4), (x1 + span - 7, mid_y + 6)],
                    fill=(INK[0], INK[1], INK[2], int(180 * aop)),
                )
            rx = x1 + span + gap
            draw_text(draw, (rx + 1, ty + 1), right, F_TAG, shadow, tracking=2.4)
            draw_text(draw, (rx, ty), right, F_TAG, tcol, tracking=2.4)

    # Intro
    place_text_block(
        [],
        INTRO_IN, INTRO_OUT,
        y0=268,
        fnt=F_TITLE,
        eyebrow="LINKWIN TRADING",
        fade_in=0.70, fade_out=0.55, rise=16,
    )
    # a second quiet line under the intro hairline
    op_i = window_opacity(t, INTRO_IN, INTRO_OUT, 0.70, 0.55)
    if op_i > 0.01:
        dy = window_rise(t, INTRO_IN, 0.70, 16)
        col = (INK[0], INK[1], INK[2], int(210 * op_i))
        sh = (20, 22, 24, int(80 * op_i))
        yy = 268 + 28 + dy
        draw_text(draw, (LEFT + 1, yy + 1), "GUANGZHOU  ·  CHINA", F_TAG, sh, tracking=2.0)
        draw_text(draw, (LEFT, yy), "GUANGZHOU  ·  CHINA", F_TAG, col, tracking=2.0)

    # Title 1
    place_text_block(
        ["From factory to port", "to your door"],
        T1_IN, T1_OUT,
        y0=268,
        fnt=F_TITLE,
        eyebrow="INTERNATIONAL TRADE",
        tracking=-0.4,
        fade_in=0.50, fade_out=0.40, rise=24,
    )

    # Title 2
    place_text_block(
        ["Sourcing  ·  OEM/ODM", "Ferroalloys  ·  Medical equipment"],
        T2_IN, T2_OUT,
        y0=260,
        fnt=F_TITLE2,
        eyebrow="WHAT WE HANDLE",
        fade_in=0.50, fade_out=0.40, rise=20,
    )

    # Title 3
    place_text_block(
        ["Shipping from China,", "handled end to end"],
        T3_IN, T3_OUT,
        y0=260,
        fnt=F_TITLE3,
        eyebrow="LINKWIN TRADING",
        tag=True,
        fade_in=0.50, fade_out=0.50, rise=22,
    )

    # End card — left-aligned in the upper water, clear of the centred tug mast
    op_e = window_opacity(t, END_IN, DURATION + 0.05, fade_in=0.80, fade_out=0.01)
    if op_e > 0.01:
        dy = window_rise(t, END_IN, 0.80, 18)
        sig = multiply_alpha(SIG_END, op_e)
        sx = LEFT
        sy = 250 + int(dy)
        im.alpha_composite(sig, (sx, sy))
        col = (INK[0], INK[1], INK[2], int(240 * op_e))
        sh = (10, 12, 14, int(90 * op_e))
        line_p = ease_out(clamp((t - END_IN) / 0.9))
        lw = int(min(sig.size[0], 220) * line_p)
        ly = sy + sig.size[1] + 26
        draw.rectangle((sx, ly, sx + lw, ly + 1), fill=(INK[0], INK[1], INK[2], int(170 * op_e)))
        url = "linkwinco.com"
        draw_text(draw, (sx + 1, ly + 20 + 1), url, F_URL, sh, tracking=2.6)
        draw_text(draw, (sx, ly + 20), url, F_URL, col, tracking=2.6)

    return im


def render_overlay(path: Path):
    cmd = [
        "ffmpeg", "-y",
        "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS),
        "-i", "pipe:0",
        "-c:v", "qtrle", "-an",
        str(path),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    assert proc.stdin is not None
    try:
        for i in range(NFRAMES):
            t = i / FPS
            fr = make_frame(t)
            proc.stdin.write(fr.tobytes())
            if i % 150 == 0:
                print(f"  overlay {i}/{NFRAMES} t={t:.2f}s", flush=True)
        proc.stdin.close()
    except BrokenPipeError:
        pass
    err = proc.stderr.read().decode("utf-8", "replace") if proc.stderr else ""
    rc = proc.wait()
    if rc != 0:
        print(err[-2000:], file=sys.stderr)
        raise SystemExit(f"ffmpeg overlay encode failed: {rc}")
    print("overlay done", path, "size", path.stat().st_size)


if __name__ == "__main__":
    out = Path(sys.argv[1] if len(sys.argv) > 1 else "/tmp/ali-overlay.mov")
    render_overlay(out)
