#!/usr/bin/env python3
"""Thai Narak Instagram Story — 2026-12-05 lunch
Art direction: Sour Broth Steam Film
Medium: motion (cinematic still + original steam/shimmer/push-in + type)

Native generateVideo / Grok Imagine was not available. HeyGen text_to_video
was rejected (768p + visible HeyGen watermark). Plate is a 9:16 HeyGen
gpt-image-2.6 still; all motion is original Python/OpenCV composite.
Do not present this as an authentic restaurant photograph.
"""
from __future__ import annotations

import math
import shutil
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path("/workspace/thai-narak-out/2026-12-05/lunch")
WORK = ROOT / "work"
QC = ROOT / "qc"
FRAMES = WORK / "frames"
FONTDIR = WORK / "fonts"
MUSIC_LIB = Path("/workspace/thai-narak-out/music")
PREP_MUSIC = MUSIC_LIB / "prep_music.sh"
TN_VENV_PY = "/workspace/tn-venv/bin/python"

W, H = 1080, 1920
# Default FPS/DURATION are overwritten from the clean footage at runtime.
FPS = 24
DURATION = 10.041667
NFRAMES = 241

PLATE_SRC = WORK / "plate-gen-v1.png"  # 1088x1920
FOOTAGE = WORK / "steam-clean-v1.mp4"  # 1088x1920, 24fps, ~10.04s, no watermark
FRAUNCES_R = Path("/workspace/thai-narak-out/fonts/fraunces/Fraunces[SOFT,WONK,opsz,wght].ttf")
FRAUNCES_I = Path("/workspace/thai-narak-out/fonts/fraunces/Fraunces-Italic[SOFT,WONK,opsz,wght].ttf")
PLEX_R = Path("/workspace/thai-narak-out/fonts/ibmplexmono/IBMPlexMono-Regular.ttf")
NOTO_SERIF = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc"
NOTO_SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
SC_INDEX = 2

TEXT_L1 = "Tom yum,"
TEXT_L2 = "with fish."
TEXT_DISH = "冬阴功酸汤鱼片"
TEXT_HOURS = "LUNCH  11:00–15:00"
TEXT_ZH = "午市"

CREAM = (244, 239, 230, 255)
DIM = (228, 219, 206, 255)

# Zoom: subtle push toward the broth. Clamped to stay in-frame.
ZOOM0, ZOOM1 = 1.0, 1.038
PIVOT = (540.0, 1020.0)

# Type fade windows (seconds)
FADE = {
    "l1": (0.85, 1.75),
    "l2": (1.45, 2.40),
    "dish": (2.20, 3.15),
    "hours": (3.05, 4.10),
}

LAST6 = [
    ("12-03 L photoreal", "/workspace/thai-narak-out/2026-12-03/lunch/story-2026-12-03-lunch-v2.jpg"),
    ("12-02 D typographic", "/workspace/thai-narak-out/2026-12-02/dinner/story-2026-12-02-dinner-v2.jpg"),
    ("12-02 L gouache", "/workspace/thai-narak-out/2026-12-02/lunch/story-2026-12-02-lunch-v1.jpg"),
    ("12-01 D kinetic", "/workspace/thai-narak-out/2026-12-01/dinner/story-2026-12-01-dinner-v2.jpg"),
    ("12-01 L typographic", "/workspace/thai-narak-out/2026-12-01/lunch/story-2026-12-01-lunch-v1.jpg"),
    ("11-30 D photo", "/workspace/thai-narak-out/2026-11-30/dinner/story-2026-11-30-dinner-v1.jpg"),
]


def instance_var(src: Path, dest: Path, **axes) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    font = TTFont(str(src))
    instancer.instantiateVariableFont(font, axes).save(str(dest))
    return dest


def font(path, size, index=None):
    if index is None:
        return ImageFont.truetype(str(path), size)
    return ImageFont.truetype(str(path), size, index=index)


def cmap_of(path, index=None):
    kw = {} if index is None else {"fontNumber": index}
    return TTFont(str(path), **kw).getBestCmap()


def assert_cmap(path, text, index=None, label=""):
    cmap = cmap_of(path, index)
    missing = [ch for ch in text if (not ch.isspace()) and ord(ch) not in cmap]
    if missing:
        raise SystemExit(f"CJK/cmap FAIL {label!r}: missing {missing} in {text!r}")


def smoothstep(t):
    t = np.clip(t, 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def fade_amt(t, start, end):
    if t <= start:
        return 0.0
    if t >= end:
        return 1.0
    return float(smoothstep((t - start) / (end - start)))


def load_plate() -> np.ndarray:
    im = Image.open(PLATE_SRC).convert("RGB")
    w, h = im.size
    if h != H:
        raise SystemExit(f"unexpected plate height {im.size}")
    x0 = (w - W) // 2
    crop = im.crop((x0, 0, x0 + W, H))
    return np.array(crop, dtype=np.uint8)


def zoom_crop(plate: np.ndarray, scale: float, pivot=PIVOT) -> np.ndarray:
    """Zoom in by `scale` (>=1) around pivot; clamp window to the plate."""
    h, w = plate.shape[:2]
    scale = max(scale, 1.0)
    cw, ch = w / scale, h / scale
    px, py = pivot
    x0 = px - cw / 2.0
    y0 = py - ch / 2.0
    x0 = min(max(x0, 0.0), w - cw)
    y0 = min(max(y0, 0.0), h - ch)
    x1, y1 = x0 + cw, y0 + ch
    # map output pixels to source
    xs = np.linspace(x0, x1 - 1e-4, w, dtype=np.float32)
    ys = np.linspace(y0, y1 - 1e-4, h, dtype=np.float32)
    map_x, map_y = np.meshgrid(xs, ys)
    return cv2.remap(plate, map_x, map_y, interpolation=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)


def zoom_params(scale: float, pivot=PIVOT):
    """Return (x0, y0, cw, ch) used by zoom_crop, for transforming masks."""
    cw, ch = W / scale, H / scale
    px, py = pivot
    x0 = px - cw / 2.0
    y0 = py - ch / 2.0
    x0 = min(max(x0, 0.0), W - cw)
    y0 = min(max(y0, 0.0), H - ch)
    return x0, y0, cw, ch


def value_noise(h, w, cell, rng):
    gh = int(math.ceil(h / cell)) + 3
    gw = int(math.ceil(w / cell)) + 3
    grid = rng.random((gh, gw)).astype(np.float32)
    return cv2.resize(grid, (w, h), interpolation=cv2.INTER_CUBIC)


def fbm2(h, w, rng, cells=(96, 48, 24, 12), persist=0.55):
    acc = np.zeros((h, w), np.float32)
    amp = 1.0
    total = 0.0
    for cell in cells:
        acc += amp * value_noise(h, w, cell, rng)
        total += amp
        amp *= persist
    return acc / total


def build_steam_volumes():
    """Precompute tall scrolling noise fields (screen space, then masked)."""
    cache = WORK / "steam-volumes.npz"
    if cache.exists():
        data = np.load(cache)
        return data["a"], data["b"], data["c"], data["warp"]
    tall = H * 3
    # three wispy fields + a warp field
    a = fbm2(tall, W, np.random.default_rng(11), cells=(120, 56, 28, 14, 7))
    b = fbm2(tall, W, np.random.default_rng(23), cells=(90, 40, 20, 10))
    c = fbm2(tall, W, np.random.default_rng(41), cells=(160, 70, 32))
    warp = fbm2(tall, W, np.random.default_rng(71), cells=(180, 80, 40))
    np.savez_compressed(cache, a=a, b=b, c=c, warp=warp)
    return a, b, c, warp


def pot_emission_mask_original() -> np.ndarray:
    """Soft mask in original plate coords: steam rises from the back of the pot."""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    # far rim / back half of the broth surface
    cx, cy, rx, ry = 530.0, 780.0, 430.0, 230.0
    ell = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2
    base = np.clip(1.0 - ell, 0, 1)
    base = base ** 0.7
    # vertical presence: strong just above the far rim, fading to the top
    # pot far rim ~ y 640-720; type band 250-520
    rise = np.clip((720.0 - yy) / 80.0, 0, 1)  # 0 below rim, 1 above
    top = np.clip((yy - 40.0) / 180.0, 0, 1)  # fade out at very top
    # keep a little steam mid-frame over the broth too (wisps from surface)
    mid = np.exp(-0.5 * ((yy - 700.0) / 220.0) ** 2)
    vert = np.clip(0.85 * rise * top + 0.35 * mid, 0, 1)
    # horizontal: a bit stronger mid-left (where photographed steam lives)
    horiz = np.exp(-0.5 * ((xx - 430.0) / 380.0) ** 2)
    mask = base * 0.25 + vert * horiz
    # cut steam off the lower pot body and table
    mask = np.where(yy > 1180, mask * np.clip((1280 - yy) / 100.0, 0, 1), mask)
    return np.clip(mask, 0, 1).astype(np.float32)


def transform_mask(mask: np.ndarray, scale: float) -> np.ndarray:
    x0, y0, cw, ch = zoom_params(scale)
    xs = np.linspace(x0, x0 + cw - 1e-4, W, dtype=np.float32)
    ys = np.linspace(y0, y0 + ch - 1e-4, H, dtype=np.float32)
    map_x, map_y = np.meshgrid(xs, ys)
    return cv2.remap(mask, map_x, map_y, interpolation=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)


def broth_mask_original(plate: np.ndarray) -> np.ndarray:
    """Soft mask of the coral broth (for shimmer), original coords."""
    r, g, b = plate[:, :, 0].astype(np.float32), plate[:, :, 1].astype(np.float32), plate[:, :, 2].astype(np.float32)
    # coral/amber: high R, mid G, low B, not the brass (brass is more yellow, similar R-G, darker below rim)
    coral = (r > 110) & (r > g + 15) & (r > b + 40) & (g > 30) & (b < 120)
    yy, xx = np.mgrid[0:H, 0:W]
    # keep inside pot opening ellipse
    cx, cy, rx, ry = 540.0, 1020.0, 470.0, 400.0
    ell = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2
    inside = ell < 1.05
    m = (coral & inside).astype(np.float32)
    m = cv2.GaussianBlur(m, (0, 0), 6)
    return np.clip(m, 0, 1)


def warp_baked_steam(frame: np.ndarray, t: float, emit: np.ndarray) -> np.ndarray:
    """Gently curl the photographed steam so it does not read as a freeze-frame."""
    h, w = frame.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    # only act in the upper/steam region
    region = np.clip((1100.0 - yy) / 200.0, 0, 1) * np.clip(yy / 80.0, 0, 1)
    amp = 5.5 * region
    phase = t * 2.0 * math.pi / 7.5
    dx = amp * np.sin(yy / 90.0 + phase) * 0.7 + amp * np.sin(xx / 130.0 + phase * 0.7) * 0.4
    dy = amp * np.cos(xx / 110.0 + phase * 1.1) * 0.45 - t * 6.0 * region * 0.15
    map_x = xx + dx
    map_y = yy + dy
    warped = cv2.remap(frame, map_x.astype(np.float32), map_y.astype(np.float32),
                       interpolation=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    # blend warp only where steam/emission lives, keep the pot sharp
    a = 0.55 * region * (0.4 + 0.6 * emit)
    a = cv2.GaussianBlur(a, (0, 0), 8)
    a = np.clip(a, 0, 0.85)[..., None]
    out = frame.astype(np.float32) * (1 - a) + warped.astype(np.float32) * a
    return np.clip(out, 0, 255).astype(np.uint8)


def sample_scroll(vol: np.ndarray, y_off: float, x_warp: np.ndarray) -> np.ndarray:
    """Sample a tall volume at vertical offset with horizontal warp (pixels)."""
    tall, w = vol.shape
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    ys = np.clip(yy + y_off, 0, tall - 1.001)
    xs = np.clip(xx + x_warp, 0, w - 1.001)
    return cv2.remap(vol, xs, ys, interpolation=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def procedural_steam_alpha(t: float, emit: np.ndarray, vols) -> np.ndarray:
    a, b, c, warp = vols
    # scroll speeds in px/sec on the tall field
    y1 = (t * 42.0) % (a.shape[0] - H - 2)
    y2 = (t * 28.0 + 400) % (b.shape[0] - H - 2)
    y3 = (t * 18.0 + 900) % (c.shape[0] - H - 2)
    # horizontal warp in pixels
    wr = sample_scroll(warp, (t * 10.0) % (warp.shape[0] - H - 2), np.zeros((H, W), np.float32))
    xw = (wr - 0.5) * 70.0
    n1 = sample_scroll(a, y1, xw)
    n2 = sample_scroll(b, y2, xw * 0.7)
    n3 = sample_scroll(c, y3, xw * 1.2)
    # vertical fibre: already scrolling; increase contrast into wisps
    def wisps(n, lo, hi):
        return smoothstep((n - lo) / (hi - lo))

    wisp = 0.70 * wisps(n1, 0.42, 0.68) + 0.45 * wisps(n2, 0.48, 0.72) + 0.25 * wisps(n3, 0.40, 0.66)
    # some thinner threads
    threads = wisps(np.abs(n1 - 0.5) * 2.0, 0.55, 0.85) * 0.35
    dens = (wisp + threads) * emit
    # slightly stronger just above the rim
    yy = np.arange(H, dtype=np.float32)[:, None]
    near_rim = np.exp(-0.5 * ((yy - 640.0) / 160.0) ** 2)
    dens = dens * (0.75 + 0.55 * near_rim)
    dens = cv2.GaussianBlur(dens.astype(np.float32), (0, 0), 2.2)
    return np.clip(dens, 0, 1)


def apply_steam(frame: np.ndarray, alpha: np.ndarray) -> np.ndarray:
    """Composite warm white steam: soft add + light screen, conservative density."""
    steam_col = np.array([255.0, 248.0, 238.0], np.float32)
    a = np.clip(alpha * 0.36, 0.0, 0.62)[..., None]
    base = frame.astype(np.float32)
    screened = 255.0 - (255.0 - base) * (255.0 - steam_col * a) / 255.0
    added = np.minimum(255.0, base + steam_col * a * 0.55)
    out = base * (1.0 - a * 0.55) + screened * (a * 0.30) + added * (a * 0.25)
    return np.clip(out, 0, 255).astype(np.uint8)


def apply_shimmer(frame: np.ndarray, t: float, broth: np.ndarray, rng) -> np.ndarray:
    h, w = frame.shape[:2]
    # slow travelling highlight
    n = fbm2(h, w, rng, cells=(64, 32, 16), persist=0.5)
    # phase-shift by scrolling a small amount
    shift = int((t * 18.0) % 40)
    n = np.roll(n, shift, axis=1)
    n = np.roll(n, int(t * 7) % 20, axis=0)
    hi = smoothstep((n - 0.55) / 0.25)
    hi = cv2.GaussianBlur(hi, (0, 0), 3.0)
    gain = (hi * broth * 0.11)[..., None]
    col = np.array([255.0, 170.0, 80.0], np.float32)
    out = frame.astype(np.float32) + col * gain
    # micro simmer: tiny displacement in broth
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dx = (n - 0.5) * 1.2 * broth
    dy = (np.roll(n, 17, axis=1) - 0.5) * 0.8 * broth
    warped = cv2.remap(frame, xx + dx, yy + dy, interpolation=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    a = (broth * 0.55)[..., None]
    mixed = frame.astype(np.float32) * (1 - a) + warped.astype(np.float32) * a
    mixed = mixed + col * gain
    return np.clip(mixed, 0, 255).astype(np.uint8)


def apply_grain(frame: np.ndarray, rng) -> np.ndarray:
    noise = rng.normal(0, 1.0, frame.shape[:2]).astype(np.float32)
    noise = cv2.GaussianBlur(noise, (0, 0), 0.4)
    out = frame.astype(np.float32) + noise[..., None] * 2.4
    return np.clip(out, 0, 255).astype(np.uint8)


def grade_for_type(frame: np.ndarray) -> np.ndarray:
    """Gentle upper-left darkening so the left lockup stays readable as steam
    moves. No boxes — a soft grade only. No lower footer grade (hours live
    in the upper stack)."""
    a = frame.astype(np.float32)
    yy = np.arange(H, dtype=np.float32)[:, None]
    xx = np.arange(W, dtype=np.float32)[None, :]
    upper = smoothstep((560.0 - yy) / 300.0) * 0.20
    left = smoothstep((640.0 - xx) / 280.0)
    upper = upper * (0.45 + 0.55 * left)
    mul = 1.0 - upper
    a *= mul[..., None]
    return np.clip(a, 0, 255).astype(np.uint8)


def prepare_fonts():
    FONTDIR.mkdir(parents=True, exist_ok=True)
    fr = instance_var(FRAUNCES_R, FONTDIR / "Fraunces-Head.ttf",
                      opsz=144, wght=530, SOFT=28, WONK=0)
    fi = instance_var(FRAUNCES_I, FONTDIR / "Fraunces-HeadItalic.ttf",
                      opsz=144, wght=430, SOFT=36, WONK=0)
    # cmap
    assert_cmap(fr, TEXT_L1, label="Fraunces L1")
    assert_cmap(fi, TEXT_L2, label="Fraunces L2")
    assert_cmap(PLEX_R, TEXT_HOURS, label="Plex hours")
    assert_cmap(NOTO_SERIF, TEXT_DISH, index=SC_INDEX, label="Noto Serif SC dish")
    assert_cmap(NOTO_SANS, TEXT_ZH, index=SC_INDEX, label="Noto Sans SC hours zh")
    fonts = {
        "l1": font(fr, 102),
        "l2": font(fi, 96),
        "dish": font(NOTO_SERIF, 34, index=SC_INDEX),
        "hours": font(PLEX_R, 22),
        "zh": font(NOTO_SANS, 22, index=SC_INDEX),
    }
    return fonts


def ink_of(size, painter) -> tuple[int, int, int, int]:
    im = Image.new("L", size, 0)
    d = ImageDraw.Draw(im)
    painter(d)
    box = im.getbbox()
    if box is None:
        raise SystemExit("no ink")
    return box


def layout_positions(fonts):
    """Left editorial lockup in the upper steam band.

    Hours sit in the same stack (not as a footer), so all ink stays
    well above y=1570 and, critically, above the end-frame pot rim
    (~y=560 after the slow push-in). Target: hours ink bottom <= 515.
    """
    f1, f2, fd = fonts["l1"], fonts["l2"], fonts["dish"]
    fh, fz = fonts["hours"], fonts["zh"]
    xl = 96  # left margin

    def p_l1(d, y):
        d.text((xl, y), TEXT_L1, font=f1, fill=255)

    b = ink_of((W, H), lambda d: p_l1(d, 254))
    y1 = 254 + (254 - b[1])
    b1 = ink_of((W, H), lambda d: p_l1(d, y1))

    y2_ink_top = b1[3] + 4

    def p_l2(d, y):
        d.text((xl, y), TEXT_L2, font=f2, fill=255)

    b2t = ink_of((W, H), lambda d: p_l2(d, y2_ink_top))
    y2 = y2_ink_top + (y2_ink_top - b2t[1])
    b2 = ink_of((W, H), lambda d: p_l2(d, y2))

    y3_ink_top = b2[3] + 10

    def p_dish(d, y):
        d.text((xl, y), TEXT_DISH, font=fd, fill=255)

    b3t = ink_of((W, H), lambda d: p_dish(d, y3_ink_top))
    y3 = y3_ink_top + (y3_ink_top - b3t[1])
    b3 = ink_of((W, H), lambda d: p_dish(d, y3))

    hours_sp = 1.8
    gap = 18
    yh_ink_top = b3[3] + 8

    def p_hours(d, yh, xh=xl):
        x = xh
        for i, ch in enumerate(TEXT_HOURS):
            d.text((x, yh), ch, font=fh, fill=255)
            x += d.textlength(ch, font=fh) + (hours_sp if i < len(TEXT_HOURS) - 1 else 0)
        d.text((x + gap, yh + 1), TEXT_ZH, font=fz, fill=255)

    bht = ink_of((W, H), lambda d: p_hours(d, yh_ink_top))
    yh = yh_ink_top + (yh_ink_top - bht[1])
    bh = ink_of((W, H), lambda d: p_hours(d, yh))

    if bh[3] > 520:
        raise SystemExit(
            f"hours ink bottom {bh[3]} would risk the end-frame pot rim (~560); "
            f"stack too tall (L1={b1}, L2={b2}, dish={b3}, hours={bh})"
        )

    pos = {
        "y1": y1, "y2": y2, "y3": y3, "yh": yh, "xh": xl,
        "xl": xl, "xr": xl,
        "hours_sp": hours_sp, "gap": gap,
        "ink": {"l1": b1, "l2": b2, "dish": b3, "hours": bh},
    }
    return pos


def render_type_layers(fonts, pos):
    """Four RGBA layers (full opacity) plus a combined shadow source."""
    layers = {}
    specs = [
        ("l1", lambda d: d.text((pos["xl"], pos["y1"]), TEXT_L1, font=fonts["l1"], fill=CREAM)),
        ("l2", lambda d: d.text((pos["xl"], pos["y2"]), TEXT_L2, font=fonts["l2"], fill=CREAM)),
        ("dish", lambda d: d.text((pos["xl"], pos["y3"]), TEXT_DISH, font=fonts["dish"], fill=CREAM)),
    ]
    for name, painter in specs:
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        painter(ImageDraw.Draw(im))
        layers[name] = im

    # hours
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = pos["xh"]
    yh = pos["yh"]
    for i, ch in enumerate(TEXT_HOURS):
        d.text((x, yh), ch, font=fonts["hours"], fill=DIM)
        x += d.textlength(ch, font=fonts["hours"]) + (pos["hours_sp"] if i < len(TEXT_HOURS) - 1 else 0)
    d.text((x + pos["gap"], yh + 1), TEXT_ZH, font=fonts["zh"], fill=DIM)
    layers["hours"] = im
    return layers


def type_shadow(layer: Image.Image, blur=10, opacity=0.55, dy=2) -> Image.Image:
    a = layer.split()[-1].point(lambda p: int(p * opacity))
    sh = Image.merge("RGBA", (Image.new("L", (W, H), 0),) * 3 + (a,))
    sh = sh.filter(ImageFilter.GaussianBlur(blur))
    canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    canvas.paste(sh, (0, dy))
    return canvas


def composite_type(frame_rgb: np.ndarray, layers, t: float) -> np.ndarray:
    im = Image.fromarray(frame_rgb, "RGB").convert("RGBA")
    for name in ("l1", "l2", "dish", "hours"):
        amt = fade_amt(t, *FADE[name])
        if amt <= 0.001:
            continue
        layer = layers[name]
        if amt < 0.999:
            r, g, b, a = layer.split()
            a = a.point(lambda p, amt=amt: int(p * amt))
            layer = Image.merge("RGBA", (r, g, b, a))
        sh = type_shadow(layer, blur=11, opacity=0.62 * amt, dy=2)
        im = Image.alpha_composite(im, sh)
        im = Image.alpha_composite(im, layer)
    return np.array(im.convert("RGB"))


def ease_in_out(t):
    # smootherstep
    t = min(max(t, 0.0), 1.0)
    return t * t * t * (t * (t * 6 - 15) + 10)


def scale_at(t):
    u = ease_in_out(t / DURATION)
    return ZOOM0 + (ZOOM1 - ZOOM0) * u


def render_frame(i, plate, emit0, broth0, vols, layers, steam_rng_seed=99):
    t = i / FPS
    scale = scale_at(t)
    frame = zoom_crop(plate, scale)
    emit = transform_mask(emit0, scale)
    broth = transform_mask(broth0, scale)
    frame = warp_baked_steam(frame, t, emit)
    dens = procedural_steam_alpha(t, emit, vols)
    frame = apply_steam(frame, dens)
    rng_sh = np.random.default_rng(1000 + i)
    frame = apply_shimmer(frame, t, broth, rng_sh)
    frame = grade_for_type(frame)
    rng_g = np.random.default_rng(2000 + i)
    frame = apply_grain(frame, rng_g)
    frame = composite_type(frame, layers, t)
    return frame


def union_ink(pos, t_full=10.0):
    boxes = [pos["ink"][k] for k in ("l1", "l2", "dish", "hours")]
    xs0 = min(b[0] for b in boxes)
    ys0 = min(b[1] for b in boxes)
    xs1 = max(b[2] for b in boxes)
    ys1 = max(b[3] for b in boxes)
    return (xs0, ys0, xs1, ys1), boxes


def bbox_assert(pos):
    (x0, y0, x1, y1), boxes = union_ink(pos)
    print(f"combined ink bbox: ({x0}, {y0}, {x1}, {y1})")
    main = [pos["ink"][k] for k in ("l1", "l2", "dish")]
    for name, b in pos["ink"].items():
        print(f"  {name}: {b}  h={b[3]-b[1]} w={b[2]-b[0]}")
        if b[0] < 0 or b[2] > W:
            raise SystemExit(f"{name} x out of frame")
        if b[1] < 250 or b[3] > 1450:
            raise SystemExit(f"{name} outside main type zone (250-1450): {b}")
        if b[3] > 1570:
            raise SystemExit(f"{name} extends below y=1570: {b}")
        # end-frame pot rim is ~y=560; keep the whole stack clear of it
        if b[3] > 520:
            raise SystemExit(f"{name} ink bottom {b[3]} may collide with the push-in pot rim (~560): {b}")
    print("bbox-assert OK")
    return (x0, y0, x1, y1)


def save_jpeg(im: Image.Image, path: Path, quality=94):
    path.parent.mkdir(parents=True, exist_ok=True)
    im.convert("RGB").save(path, "JPEG", quality=quality, subsampling=0, optimize=True)


def cjk_crops(frame_img: Image.Image, pos, fonts):
    QC.mkdir(parents=True, exist_ok=True)
    # tight 1x and 2x of every Chinese line
    for name, key, pad in (("dish", "dish", 16), ("hours-zh", "hours", 16)):
        # For hours, crop just the ZH glyph region
        if key == "dish":
            box = pos["ink"]["dish"]
        else:
            # measure zh only
            im = Image.new("L", (W, H), 0)
            d = ImageDraw.Draw(im)
            x = pos["xh"]
            # skip english
            hw = sum(d.textlength(ch, font=fonts["hours"]) for ch in TEXT_HOURS) + pos["hours_sp"] * (len(TEXT_HOURS) - 1)
            d.text((x + hw + pos["gap"], pos["yh"] + 1), TEXT_ZH, font=fonts["zh"], fill=255)
            box = im.getbbox()
        x0, y0, x1, y1 = box
        crop = frame_img.crop((x0 - pad, y0 - pad, x1 + pad, y1 + pad))
        crop.save(QC / f"cjk-{name}-tight-1x.png")
        crop.resize((crop.width * 2, crop.height * 2), Image.Resampling.NEAREST).save(QC / f"cjk-{name}-tight-2x.png")
        # looser 1x 2x
        pad2 = 28
        crop2 = frame_img.crop((x0 - pad2, y0 - pad2, x1 + pad2, y1 + pad2))
        crop2.save(QC / f"cjk-{name}-1x.png")
        crop2.resize((crop2.width * 2, crop2.height * 2), Image.Resampling.NEAREST).save(QC / f"cjk-{name}-2x.png")


def safe_zone_guide(final: Image.Image, ink, dest: Path):
    im = final.convert("RGB").copy()
    d = ImageDraw.Draw(im, "RGBA")
    # forbidden
    d.rectangle((0, 0, W - 1, 249), fill=(255, 60, 60, 50), outline=(255, 220, 0, 200), width=2)
    d.rectangle((0, 1650, W - 1, H - 1), fill=(255, 60, 60, 50), outline=(255, 80, 80, 200), width=2)
    d.line((0, 1450, W, 1450), fill=(255, 180, 0, 200), width=2)
    d.line((0, 1570, W, 1570), fill=(80, 200, 255, 200), width=2)
    x0, y0, x1, y1 = ink
    d.rectangle((x0, y0, x1, y1), outline=(80, 255, 120, 255), width=2)
    try:
        fnt = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 22)
    except Exception:
        fnt = ImageFont.load_default()
    d.text((16, 16), "SAFE: top 250 / main 1450 / hours 1570 / hard 1650", font=fnt, fill=(255, 255, 200))
    save_jpeg(im, dest, quality=90)


def contact_sheet(poster: Path, dest: Path):
    thumbs = []
    labels = []
    for lab, p in LAST6 + [("12-05 L THIS", str(poster))]:
        im = Image.open(p).convert("RGB").resize((270, 480), Image.Resampling.LANCZOS)
        thumbs.append(im)
        labels.append(lab)
    cols, rows = 7, 1
    pad, label_h, margin = 12, 36, 24
    tw, th = 270, 480
    canvas_w = margin * 2 + cols * tw + (cols - 1) * pad
    canvas_h = margin * 2 + rows * (th + label_h) + 40
    canvas = Image.new("RGB", (canvas_w, canvas_h), (18, 16, 14))
    d = ImageDraw.Draw(canvas)
    try:
        fnt = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16)
        fnt2 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 20)
    except Exception:
        fnt = fnt2 = ImageFont.load_default()
    d.text((margin, 10), "Last 6 published + today (2026-12-05 lunch, Sour Broth Steam Film)", font=fnt2, fill=(230, 220, 210))
    for i, (im, lab) in enumerate(zip(thumbs, labels)):
        x = margin + i * (tw + pad)
        y = margin + 40
        canvas.paste(im, (x, y))
        color = (255, 210, 140) if "THIS" in lab else (200, 196, 188)
        d.text((x, y + th + 8), lab, font=fnt, fill=color)
    dest.parent.mkdir(parents=True, exist_ok=True)
    save_jpeg(canvas, dest, quality=92)
    # also a copy under lunch root as requested: qc/contact-sheet-last6.jpg
    return dest


def prep_music(out_m4a: Path, duration=DURATION):
    track = MUSIC_LIB / "chill-lofi-65bpm-lofi-03.mp3"
    start = 1.1
    fade = 2.5
    out_m4a.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["bash", str(PREP_MUSIC), str(track), str(start), str(duration), str(out_m4a), str(fade)]
    print("prep_music:", " ".join(cmd))
    subprocess.check_call(cmd)
    return {
        "track": "Lo-Fi 03 / Lily J",
        "file": track.name,
        "in": start,
        "out": start + duration,
        "fade": fade,
        "m4a": str(out_m4a),
    }


def measure_loudness(path: Path):
    proc = subprocess.run(
        ["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"],
        capture_output=True, text=True,
    )
    err = proc.stderr
    I = TP = None
    for line in err.splitlines():
        line = line.strip()
        if line.startswith("I:"):
            I = float(line.split()[1])
        if line.startswith("Peak:"):
            TP = float(line.split()[1])
    return I, TP, err


def encode_mp4(frame_dir: Path, audio: Path, dest: Path, fps=FPS, duration=DURATION):
    dest.parent.mkdir(parents=True, exist_ok=True)
    cmd = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-framerate", str(fps),
        "-i", str(frame_dir / "%04d.png"),
        "-i", str(audio),
        "-map", "0:v:0", "-map", "1:a:0",
        "-c:v", "libx264", "-profile:v", "high", "-pix_fmt", "yuv420p",
        "-crf", "16", "-preset", "slow", "-bf", "2",
        "-movflags", "+faststart",
        "-c:a", "copy",
        "-r", str(fps),
        "-t", f"{duration:.6f}",
        str(dest),
    ]
    print("encode:", " ".join(cmd))
    subprocess.check_call(cmd)
    # bitrate report
    probe = subprocess.check_output(
        ["ffprobe", "-v", "error", "-show_entries",
         "format=duration,bit_rate,size:stream=codec_name,width,height,avg_frame_rate,bit_rate,pix_fmt",
         "-of", "default=nw=1", str(dest)],
        text=True,
    )
    print(probe)
    return probe


def extract_qc_frames(mp4: Path, poster_t=6.2, duration=DURATION):
    QC.mkdir(exist_ok=True)
    shots = {
        "frame-start": 0.0,
        "frame-type-l1": 1.8,
        "frame-type-l2": 2.5,
        "frame-type-dish": 3.3,
        "frame-type-hours": 4.3,
        "frame-mid": 5.0,
        "frame-poster": poster_t,
        "frame-end": max(0.0, duration - 0.05),
    }
    for name, t in shots.items():
        dest = QC / f"{name}.jpg"
        subprocess.check_call([
            "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
            "-ss", f"{t:.3f}", "-i", str(mp4), "-vframes", "1",
            "-q:v", "2", str(dest),
        ])
    return shots


def render_sequence(plate, emit0, broth0, vols, layers, nframes=NFRAMES, start=0):
    FRAMES.mkdir(parents=True, exist_ok=True)
    for i in range(start, nframes):
        frame = render_frame(i, plate, emit0, broth0, vols, layers)
        Image.fromarray(frame).save(FRAMES / f"{i:04d}.png")
        if i % 30 == 0 or i == nframes - 1:
            print(f"  frame {i+1}/{nframes}")


def preview_strip(plate, emit0, broth0, vols, layers, times, dest):
    imgs = []
    for t in times:
        i = min(int(round(t * FPS)), NFRAMES - 1)
        fr = render_frame(i, plate, emit0, broth0, vols, layers)
        imgs.append(Image.fromarray(fr).resize((270, 480), Image.Resampling.LANCZOS))
    pad = 8
    canvas = Image.new("RGB", (pad + len(imgs) * (270 + pad), 480 + pad * 2 + 24), (10, 8, 8))
    d = ImageDraw.Draw(canvas)
    for i, im in enumerate(imgs):
        x = pad + i * (270 + pad)
        canvas.paste(im, (x, pad))
        d.text((x, 480 + pad + 4), f"t={times[i]:.1f}s", fill=(220, 210, 200))
    save_jpeg(canvas, dest, quality=90)


def crop_1080(im: Image.Image) -> Image.Image:
    """Centre-crop 4px each side: 1088x1920 -> 1080x1920."""
    w, h = im.size
    if (w, h) == (W, H):
        return im.convert("RGB")
    if w == 1088 and h == 1920:
        return im.crop((4, 0, 1084, 1920)).convert("RGB")
    # fallback: scale then crop
    im = im.convert("RGB")
    scale = H / h
    nw, nh = int(round(w * scale)), H
    im = im.resize((nw, nh), Image.Resampling.LANCZOS)
    x0 = (nw - W) // 2
    return im.crop((x0, 0, x0 + W, H))


def load_footage_frame(src: Path, t: float) -> Image.Image:
    tmp = WORK / "_fframe.png"
    subprocess.check_call([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-ss", f"{t:.4f}", "-i", str(src), "-vframes", "1", str(tmp),
    ])
    return crop_1080(Image.open(tmp))


def composite_footage_frame(src_img: Image.Image, layers, t: float) -> Image.Image:
    frame = np.array(crop_1080(src_img), dtype=np.uint8)
    frame = grade_for_type(frame)
    frame = composite_type(frame, layers, t)
    return Image.fromarray(frame)


def extract_footage_pngs(src: Path, dest_dir: Path) -> tuple[int, float, int]:
    """Extract all frames, centre-cropped to 1080x1920, as 0000.png…"""
    dest_dir.mkdir(parents=True, exist_ok=True)
    raw = WORK / "footage-raw-frames"
    if raw.exists():
        shutil.rmtree(raw)
    raw.mkdir(parents=True)
    # video stream only, native 24fps
    subprocess.check_call([
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-i", str(src), "-map", "0:v:0", "-vsync", "0",
        str(raw / "%04d.png"),
    ])
    frames = sorted(raw.glob("*.png"))
    # ffmpeg 1-indexed %04d; we want 0-indexed in dest
    for i, fp in enumerate(frames):
        im = crop_1080(Image.open(fp))
        im.save(dest_dir / f"{i:04d}.png")
    n = len(frames)
    # probe
    info = subprocess.check_output([
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=r_frame_rate,nb_frames,duration",
        "-of", "default=nw=1", str(src),
    ], text=True)
    print(info)
    # 241 frames at 24 fps
    fps = 24.0
    for line in info.splitlines():
        if line.startswith("r_frame_rate="):
            a, b = line.split("=", 1)[1].split("/")
            fps = float(a) / float(b)
    duration = n / fps
    return n, duration, int(round(fps)) if abs(fps - round(fps)) < 1e-6 else fps


def render_composited_frames(src_dir: Path, out_dir: Path, layers, fps: float):
    out_dir.mkdir(parents=True, exist_ok=True)
    frames = sorted(src_dir.glob("*.png"))
    n = len(frames)
    for i, fp in enumerate(frames):
        t = i / fps
        im = Image.open(fp)
        out = composite_footage_frame(im, layers, t)
        out.save(out_dir / f"{i:04d}.png")
        if i % 24 == 0 or i == n - 1:
            print(f"  composite {i+1}/{n}  t={t:.2f}s")
    return n


def main():
    mode = "full"
    if len(sys.argv) > 1:
        mode = sys.argv[1]

    WORK.mkdir(parents=True, exist_ok=True)
    QC.mkdir(parents=True, exist_ok=True)

    if not FOOTAGE.exists():
        raise SystemExit(f"missing clean footage: {FOOTAGE}")

    print("fonts…")
    fonts = prepare_fonts()
    pos = layout_positions(fonts)
    ink = bbox_assert(pos)
    layers = render_type_layers(fonts, pos)

    cropped_dir = WORK / "footage-1080"
    comp_dir = WORK / "frames-composited"

    if mode in ("preview", "preview-footage", "full") and not any(cropped_dir.glob("*.png")):
        print("extract + crop footage…")
        # For preview, extract only key times via ffmpeg -ss to go faster
        pass

    if mode in ("preview", "preview-footage"):
        times = [0.0, 1.0, 2.0, 3.5, 5.0, 6.2, 8.0, 9.9]
        thumbs = []
        for t in times:
            src = load_footage_frame(FOOTAGE, t)
            out = composite_footage_frame(src, layers, t)
            name = f"prev-left-{t:.1f}s".replace(".", "p")
            save_jpeg(out, WORK / f"{name}.jpg")
            out.resize((540, 960), Image.Resampling.LANCZOS).save(f"/tmp/{name}.jpg", quality=90)
            thumbs.append(out.resize((270, 480), Image.Resampling.LANCZOS))
            print("preview", t)
        pad = 8
        canvas = Image.new("RGB", (pad + len(thumbs) * (270 + pad), 480 + pad * 2 + 24), (10, 8, 8))
        d = ImageDraw.Draw(canvas)
        for i, im in enumerate(thumbs):
            x = pad + i * (270 + pad)
            canvas.paste(im, (x, pad))
            d.text((x, 480 + pad + 4), f"t={times[i]:.1f}s", fill=(220, 210, 200))
        save_jpeg(canvas, WORK / "preview-strip-left.jpg", quality=90)
        print("preview written")
        return

    print("extract + crop all footage frames…")
    n, duration, fps = extract_footage_pngs(FOOTAGE, cropped_dir)
    print(f"footage: {n} frames, {fps} fps, {duration:.4f}s")

    print("music…")
    music_m4a = WORK / "music-lofi03-1.1.m4a"
    meta = prep_music(music_m4a, duration=duration)
    I, TP, _ = measure_loudness(music_m4a)
    print(f"music loudness I={I} LUFS  TP={TP} dBTP")
    if I is None or TP is None:
        raise SystemExit("could not read LUFS/TP")
    # QC: target -14 LUFS, TP <= -1 dBTP
    if abs(I - (-14.0)) > 0.6:
        print(f"WARNING: integrated loudness {I} LUFS off target -14")
    if TP > -1.0 + 0.05:
        raise SystemExit(f"true peak {TP} dBTP exceeds -1 dBTP")
    meta["I"] = I
    meta["TP"] = TP
    (WORK / "music-meta.txt").write_text(repr(meta) + "\n")

    print("composite type onto every frame…")
    if comp_dir.exists():
        shutil.rmtree(comp_dir)
    render_composited_frames(cropped_dir, comp_dir, layers, float(fps))

    mp4 = ROOT / "story-2026-12-05-lunch-v1.mp4"
    print("encode…")
    probe = encode_mp4(comp_dir, music_m4a, mp4, fps=fps, duration=duration)

    poster_t = 6.2
    poster_i = min(int(round(poster_t * float(fps))), n - 1)
    poster_frame = Image.open(comp_dir / f"{poster_i:04d}.png")
    poster = ROOT / "story-2026-12-05-lunch-v1.jpg"
    save_jpeg(poster_frame, poster, quality=94)

    print("QC stills…")
    extract_qc_frames(mp4, poster_t=poster_t, duration=duration)
    for name, i in {
        "frame-start": 0,
        "frame-mid": min(int(round(5.0 * float(fps))), n - 1),
        "frame-end": n - 1,
        "frame-poster": poster_i,
        "frame-type-l1": min(int(round(1.8 * float(fps))), n - 1),
        "frame-type-l2": min(int(round(2.5 * float(fps))), n - 1),
        "frame-type-dish": min(int(round(3.3 * float(fps))), n - 1),
        "frame-type-hours": min(int(round(4.3 * float(fps))), n - 1),
    }.items():
        im = Image.open(comp_dir / f"{i:04d}.png")
        save_jpeg(im, QC / f"{name}.jpg", quality=94)

    cjk_crops(poster_frame, pos, fonts)
    safe_zone_guide(poster_frame, ink, QC / "safe-zone-guide.jpg")
    contact_sheet(poster, QC / "contact-sheet-last6.jpg")
    poster_frame.resize((540, 960), Image.Resampling.LANCZOS).save("/tmp/poster-v1-half.jpg", quality=90)

    print("DONE")
    print("MP4", mp4)
    print("POSTER", poster)
    print("ink", ink)
    print("music", meta)
    print("duration", duration, "fps", fps, "frames", n)
    print(probe)


if __name__ == "__main__":
    main()
