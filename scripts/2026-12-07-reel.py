#!/usr/bin/env python3
"""7 Dec 2026 @linkwinco Reel — “Bolt Witness”.

Educational how-it-works: the container seal. A photographed high-security
bolt (pin + barrel) is composited as a physical object onto a real container
door and animated in space — slamming through the hasp, locking, the number
coming into register. Not a typographic grid, not Ken Burns on still plates.

Do not run this as a previous-day template; it is written fresh for this film.
"""
from __future__ import annotations

import json
import math
import os
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

DAY = ROOT / "posts" / "2026-12-07"
REEL = DAY / "reel"
ASSETS = REEL / "assets"
AUDIO = DAY / "audio"
PREVIEW = REEL / "preview"
FRAMES = Path("/tmp/bolt-witness-frames")
PHOTO_PIN_SRC = ROOT / "photos" / "reel-bolt-seal-patel.png"
PHOTO_DOOR_SRC = ROOT / "photos" / "reel-container-door-kolkata-0360.jpg"
FONT_TEKTUR = ROOT / "fonts" / "tektur" / "Tektur-Variable.ttf"
FONT_FIGTREE = ROOT / "fonts" / "figtree" / "Figtree-Variable.ttf"

W, H = 1080, 1920
FPS60, FPS30 = 60, 30
DURATION = 22.0  # 11 bars at 120 BPM
BAR = 2.0
# Ramp It Up — first downbeat of the drop
MUSIC_IN = 16.894
MUSIC_LEN = DURATION

# Palette — Bolt Witness
ZINC = (232, 228, 218)       # #E8E4DA
PAPER = (246, 243, 236)      # #F6F3EC  (type + mark)
CYAN = (0, 179, 184)         # #00B3B8
GRAPHITE = (14, 16, 18)      # #0E1012
STEEL = (28, 32, 36)
MUTE = (138, 145, 150)
OXIDE = (184, 90, 58)        # restrained, STOP only
INK = (18, 18, 20)

# 9:16 crop of the Kolkata door (excludes the dirty bumper)
DOOR_BOX = (300, 150, 2325, 3750)  # 2025 x 3600

# Lower-handle catch (normalized in the crop) — pin slams through here
LOCK = (0.675, 0.585)
# Barrel number, once locked, sits just right of the catch
BARREL_POS = (0.825, 0.585)

SAFE_TOP = 262
SAFE_BOTTOM = 1600  # keep type above the ~320 px caption zone


def font(path: Path, size: int, weight: int) -> ImageFont.FreeTypeFont:
    f = ImageFont.truetype(str(path), size=size)
    axes = f.get_variation_axes()
    vals = []
    for a in axes:
        name = a.get("name") or a.get("tag")
        if name in (b"Weight", "Weight", "wght", b"wght"):
            lo, hi = a["minimum"], a["maximum"]
            vals.append(max(lo, min(hi, weight)))
        else:
            vals.append(a.get("default", a["minimum"]))
    if vals:
        f.set_variation_by_axes(vals)
    return f


def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def lerp(a, b, t):
    return a + (b - a) * t


def ease_out_cubic(t):
    t = clamp(t)
    return 1 - (1 - t) ** 3


def ease_in_out_cubic(t):
    t = clamp(t)
    return 4 * t * t * t if t < 0.5 else 1 - (-2 * t + 2) ** 3 / 2


def ease_out_expo(t):
    t = clamp(t)
    return 0 if t == 0 else 1 - 2 ** (-10 * t)


def ease_out_back(t, s=1.2):
    t = clamp(t)
    return 1 + (s + 1) * (t - 1) ** 3 + s * (t - 1) ** 2


def smoothstep(t):
    t = clamp(t)
    return t * t * (3 - 2 * t)


def seg(t, t0, t1):
    if t1 <= t0:
        return 1.0 if t >= t0 else 0.0
    return clamp((t - t0) / (t1 - t0))


# ---------------------------------------------------------------------------
# Assets
# ---------------------------------------------------------------------------
def prepare_cutouts():
    """Re-extract pin and barrel if the PNGs are missing."""
    pin_p, bar_p = ASSETS / "pin.png", ASSETS / "barrel.png"
    if pin_p.exists() and bar_p.exists():
        return
    import cv2
    src = cv2.imread(str(PHOTO_PIN_SRC))

    def extract(box, mode):
        x0, y0, x1, y1 = box
        pad = 20
        X0, Y0 = max(0, x0 - pad), max(0, y0 - pad)
        X1, Y1 = min(src.shape[1], x1 + pad), min(src.shape[0], y1 + pad)
        roi = src[Y0:Y1, X0:X1].copy()
        h, w = roi.shape[:2]
        mask = np.zeros((h, w), np.uint8)
        rect = (8, 8, w - 16, h - 16)
        bgd = np.zeros((1, 65), np.float64)
        fgd = np.zeros((1, 65), np.float64)
        cv2.grabCut(roi, mask, rect, bgd, fgd, 6, cv2.GC_INIT_WITH_RECT)
        hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
        H, S, V = hsv[:, :, 0], hsv[:, :, 1], hsv[:, :, 2]
        wood = (H >= 8) & (H <= 32) & (S >= 40) & (V >= 60)
        blue = (H >= 90) & (H <= 130) & (S >= 40)
        metal = (S < 45) & (V > 70)
        sure_fg = metal & ~wood if mode == "pin" else blue
        mask[wood] = cv2.GC_BGD
        mask[sure_fg] = cv2.GC_FGD
        cv2.grabCut(roi, mask, rect, bgd, fgd, 4, cv2.GC_INIT_WITH_MASK)
        fg = (mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD)
        num, labels, stats, _ = cv2.connectedComponentsWithStats(fg.astype(np.uint8), 8)
        if num > 1:
            keep = 1 + int(np.argmax(stats[1:, cv2.CC_STAT_AREA]))
            fg = labels == keep
        alpha = (fg.astype(np.uint8) * 255)
        k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
        alpha = cv2.morphologyEx(alpha, cv2.MORPH_CLOSE, k)
        alpha = cv2.GaussianBlur(alpha, (5, 5), 1.2)
        rgba = cv2.cvtColor(roi, cv2.COLOR_BGR2BGRA)
        rgba[:, :, 3] = alpha
        ys, xs = np.where(alpha > 10)
        xA, xB = max(0, xs.min() - 4), min(w, xs.max() + 5)
        yA, yB = max(0, ys.min() - 4), min(h, ys.max() + 5)
        return Image.fromarray(cv2.cvtColor(rgba[yA:yB, xA:xB], cv2.COLOR_BGRA2RGBA))

    ASSETS.mkdir(parents=True, exist_ok=True)
    extract((660, 400, 1575, 650), "pin").save(pin_p)
    extract((1670, 385, 2075, 650), "barrel").save(bar_p)


def grade_door() -> Image.Image:
    """Cool zinc/graphite grade of the 9:16 door crop, saved for reuse."""
    out = ASSETS / "door-graded.jpg"
    if out.exists():
        return Image.open(out).convert("RGB")
    im = Image.open(PHOTO_DOOR_SRC).convert("RGB")
    im = im.crop(DOOR_BOX)
    arr = np.asarray(im).astype(np.float32)
    # Cooler, slightly tighter contrast — brushed zinc / graphite steel
    r, g, b = arr[:, :, 0], arr[:, :, 1], arr[:, :, 2]
    r = r * 0.90 + 4
    g = g * 0.95 + 2
    b = b * 1.04
    arr[:, :, 0], arr[:, :, 1], arr[:, :, 2] = r, g, b
    arr = (arr - 128.0) * 1.10 + 118.0
    # Soft vignette
    h, w = arr.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    cx, cy = w * 0.55, h * 0.48
    rad = math.hypot(w, h) * 0.62
    vig = np.clip(1.0 - (np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2) / rad) ** 2 * 0.38, 0.55, 1.0)
    arr *= vig[..., None]
    arr = np.clip(arr, 0, 255).astype(np.uint8)
    im = Image.fromarray(arr, "RGB")
    # Fit exactly 2025x3600 already 9:16; save full-res crop
    im.save(out, quality=95)
    return im


def make_occluder(door: Image.Image) -> Image.Image:
    """Foreground strip of the right locking bar + handle keep, so the pin reads as going through the hasp."""
    out = ASSETS / "occluder.png"
    if out.exists():
        return Image.open(out).convert("RGBA")
    w, h = door.size
    arr = np.asarray(door).astype(np.float32)
    # Right vertical bar is around x 0.69–0.81; keep plate ~0.60–0.73, y 0.54–0.63
    xs0, xs1 = int(0.60 * w), int(0.83 * w)
    # Build a mask: bar is pale / zinc, door is mid grey-blue
    roi = arr[:, xs0:xs1]
    r, g, b = roi[:, :, 0], roi[:, :, 1], roi[:, :, 2]
    luma = 0.3 * r + 0.59 * g + 0.11 * b
    # bar and keep are lighter than the door skin
    pale = luma > 145
    # also accept mid metal (keep can be slightly darker)
    mid = (luma > 115) & (np.abs(r - b) < 35)
    mask = (pale | mid).astype(np.uint8) * 255
    # restrict to the bar column plus the keep island
    # clean
    from PIL import ImageFilter as _F
    m = Image.fromarray(mask, "L")
    m = m.filter(_F.MaxFilter(5)).filter(_F.MinFilter(5)).filter(_F.MaxFilter(3))
    # drop small crumbs
    ma = np.array(m)
    # keep only columns that have a tall vertical run (the bar) or the keep row-band
    col_sum = (ma > 128).sum(axis=0)
    barish = col_sum > h * 0.25
    # dilate barish a little
    bar_idx = np.where(barish)[0]
    keep_band = np.zeros_like(ma, dtype=bool)
    yk0, yk1 = int(0.52 * h), int(0.66 * h)
    keep_band[yk0:yk1, :] = ma[yk0:yk1, :] > 80
    final = np.zeros_like(ma)
    if len(bar_idx):
        a, b2 = max(0, bar_idx.min() - 4), min(ma.shape[1], bar_idx.max() + 5)
        final[:, a:b2] = ma[:, a:b2]
    final[keep_band] = np.maximum(final[keep_band], ma[keep_band])
    # feather
    fm = Image.fromarray(final, "L").filter(_F.GaussianBlur(1.4))
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    crop = door.crop((xs0, 0, xs1, h)).convert("RGBA")
    crop.putalpha(fm)
    layer.paste(crop, (xs0, 0), crop)
    layer.save(out)
    return layer


def grade_pin(im: Image.Image) -> Image.Image:
    """Cool and lift the photographed pin slightly so it reads as zinc, not olive."""
    arr = np.asarray(im).astype(np.float32)
    rgb, a = arr[:, :, :3], arr[:, :, 3]
    rgb[:, :, 0] = rgb[:, :, 0] * 0.96 + 8
    rgb[:, :, 1] = rgb[:, :, 1] * 0.97 + 6
    rgb[:, :, 2] = rgb[:, :, 2] * 1.05 + 10
    rgb = np.clip(rgb, 0, 255)
    out = np.dstack([rgb, a]).astype(np.uint8)
    return Image.fromarray(out, "RGBA")


def render_logo() -> Image.Image:
    """Official linkwin_mark signature, all-white, for 1 Dec lower-left grid."""
    out = ASSETS / "logo-white.png"
    if out.exists():
        return Image.open(out).convert("RGBA")
    from linkwin_mark import MARK_CSS, signature
    from playwright.sync_api import sync_playwright

    html = f"""<!doctype html><html><head><meta charset="utf-8">
<style>
html,body{{margin:0;background:transparent;}}
{MARK_CSS}
.lw-sig{{
  --lw-sig-h:50px;
  --lw-seal:#F6F3EC;
  --lw-ink:#F6F3EC;
  padding:20px 24px 20px 16px;
}}
.lw-sig .lw-en{{opacity:.9}}
</style></head>
<body>{signature()}</body></html>"""
    html_path = ASSETS / "logo.html"
    html_path.write_text(html, encoding="utf-8")
    chrome = os.environ.get("CHROME", "/usr/bin/google-chrome")
    with sync_playwright() as p:
        browser = p.chromium.launch(
            executable_path=chrome,
            args=["--font-render-hinting=none", "--force-color-profile=srgb"],
        )
        # Wide enough for seal 50 + rule + wordmarks
        page = browser.new_page(
            viewport={"width": 700, "height": 160},
            device_scale_factor=2,
        )
        page.goto(html_path.resolve().as_uri())
        page.wait_for_timeout(80)
        box = page.locator(".lw-sig").bounding_box()
        png = page.screenshot(type="png", omit_background=True)
        browser.close()
    im = Image.open(__import__("io").BytesIO(png)).convert("RGBA")
    if box:
        # device_scale_factor 2
        x, y, w, h = [int(round(v * 2)) for v in (box["x"], box["y"], box["width"], box["height"])]
        pad = 8
        im = im.crop((max(0, x - pad), max(0, y - pad), min(im.width, x + w + pad), min(im.height, y + h + pad)))
    # Down to 1x (we rendered @2x)
    im = im.resize((im.width // 2, im.height // 2), Image.Resampling.LANCZOS)
    alpha = im.split()[-1]
    bbox = alpha.point(lambda v: 255 if v > 8 else 0).getbbox()
    if bbox:
        pad = 6
        x0, y0, x1, y1 = bbox
        im = im.crop((max(0, x0 - pad), max(0, y0 - pad), min(im.width, x1 + pad), min(im.height, y1 + pad)))
    im.save(out)
    return im


def make_bl_card(seal_no: str, mismatch: bool = False) -> Image.Image:
    """A simple generic bill-of-lading card (not a carrier's copyrighted form)."""
    cw, ch = 640, 340
    im = Image.new("RGB", (cw, ch), (240, 238, 232))
    d = ImageDraw.Draw(im)
    accent = OXIDE if mismatch else CYAN
    d.rectangle((0, 0, cw - 1, ch - 1), outline=(42, 46, 50), width=2)
    d.rectangle((0, 0, 8, ch), fill=accent)
    title = font(FONT_TEKTUR, 26, 700)
    body = font(FONT_FIGTREE, 20, 550)
    small = font(FONT_FIGTREE, 14, 500)
    label = font(FONT_FIGTREE, 12, 600)
    d.text((28, 16), "BILL OF LADING", font=title, fill=INK)
    d.text((28, 48), "SPECIMEN  ·  OCEAN FREIGHT", font=small, fill=(100, 100, 104))
    d.line((28, 70, cw - 24, 70), fill=(200, 196, 188), width=1)
    rows = [
        ("Port of loading", "SHANGHAI, CN"),
        ("Port of discharge", "ROTTERDAM, NL"),
        ("Container", "ABCD 123456-7"),
    ]
    y = 84
    for lab, val in rows:
        d.text((28, y), lab.upper(), font=label, fill=(110, 110, 114))
        d.text((220, y - 2), val, font=body, fill=INK)
        y += 36
    d.rectangle((28, y + 4, cw - 24, ch - 16), outline=accent, width=2)
    d.text((40, y + 12), "SEAL NO.", font=label, fill=accent)
    numf = font(FONT_TEKTUR, 40, 800)
    d.text((40, y + 30), seal_no, font=numf, fill=OXIDE if mismatch else INK)
    if mismatch:
        d.text((250, y + 42), "DOES NOT MATCH", font=font(FONT_FIGTREE, 16, 700), fill=OXIDE)
    return im.convert("RGBA")


def load_sprites():
    prepare_cutouts()
    pin = grade_pin(Image.open(ASSETS / "pin.png").convert("RGBA"))
    barrel = Image.open(ASSETS / "barrel.png").convert("RGBA")
    door = grade_door()
    occluder = make_occluder(door)
    logo = render_logo()
    bl_ok = make_bl_card("000001", False)
    bl_bad = make_bl_card("000187", True)
    return dict(pin=pin, barrel=barrel, door=door, occluder=occluder, logo=logo, bl_ok=bl_ok, bl_bad=bl_bad)


# ---------------------------------------------------------------------------
# Compositing
# ---------------------------------------------------------------------------
def drop_shadow(sprite: Image.Image, offset=(8, 10), blur=8, opacity=0.45) -> Image.Image:
    a = sprite.split()[-1].point(lambda p: int(p * opacity))
    sh = Image.new("RGBA", sprite.size, (0, 0, 0, 0))
    sh.putalpha(a)
    # pad for blur + offset
    pad = blur * 3 + max(abs(offset[0]), abs(offset[1])) + 2
    canvas = Image.new("RGBA", (sprite.width + pad * 2, sprite.height + pad * 2), (0, 0, 0, 0))
    canvas.paste(sh, (pad + offset[0], pad + offset[1]), sh)
    canvas = canvas.filter(ImageFilter.GaussianBlur(blur))
    canvas.paste(sprite, (pad, pad), sprite)
    return canvas


def paste_centered(base: Image.Image, sprite: Image.Image, cx, cy, angle=0.0, scale=1.0, opacity=1.0, shadow=True):
    """Paste a sprite at canvas centre (cx, cy) with rotation (deg) and scale."""
    if scale <= 0.02 or opacity <= 0.01:
        return base
    im = sprite
    if scale != 1.0:
        nw = max(1, int(round(im.width * scale)))
        nh = max(1, int(round(im.height * scale)))
        im = im.resize((nw, nh), Image.Resampling.LANCZOS)
    if abs(angle) > 0.05:
        im = im.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True)
    if shadow:
        # shadow scales down a little when the object is closer (large scale)
        blur = max(4, int(10 / max(scale, 0.4)))
        opac = 0.40 * clamp(opacity)
        im = drop_shadow(im, offset=(int(10 * scale), int(12 * scale)), blur=blur, opacity=opac)
    if opacity < 0.999:
        a = im.split()[-1].point(lambda p, o=opacity: int(p * o))
        im.putalpha(a)
    x = int(round(cx - im.width / 2))
    y = int(round(cy - im.height / 2))
    base.alpha_composite(im, (x, y))
    return base


def camera_crop(door: Image.Image, zoom: float, cx: float, cy: float) -> Image.Image:
    """Return a 1080x1920 view of the door. (cx, cy) are normalized 0–1 in the door."""
    dw, dh = door.size
    # zoom 1 = the full door fills the frame
    vw, vh = dw / zoom, dh / zoom
    px, py = cx * dw, cy * dh
    left = px - vw / 2
    top = py - vh / 2
    # clamp so we stay inside the door
    left = min(max(0, left), dw - vw)
    top = min(max(0, top), dh - vh)
    # crop via resize of a precise box (float)
    # Use transform for subpixel
    # box in door pixels
    box = (left, top, left + vw, top + vh)
    view = door.transform((W, H), Image.Transform.EXTENT, box, Image.Resampling.BICUBIC)
    return view, (left, top, vw, vh)


def door_to_canvas(nx, ny, cam):
    """Normalized door coords → canvas pixels given camera window."""
    left, top, vw, vh = cam
    dw_x = nx  # 0-1
    # We need door pixel first — but cam is already in door pixels and door size
    # Reconstruct: nx is 0-1 of full door
    return None  # filled by a closure below


def to_canvas(nx, ny, cam, door_size):
    left, top, vw, vh = cam
    dw, dh = door_size
    dx, dy = nx * dw, ny * dh
    return (dx - left) / vw * W, (dy - top) / vh * H


def scale_for_zoom(base_scale, zoom, cam_zoom_ref=1.0):
    return base_scale * (zoom / cam_zoom_ref)




# ---------------------------------------------------------------------------
# Scene
# ---------------------------------------------------------------------------
# Cuts on 120 BPM bars: 0 / 4 / 6 / 10 / 14 / 16 / 18 / 22
# 0-4 hook, 4-6 title, 6-10 what it is, 10-14 the check,
# 14-16 twist, 16-18 tip, 18-22 end card

def scene(t: float) -> dict:
    # Physical rest poses: pin centre and barrel on the lower-handle keep
    PIN_POS = (0.670, 0.585)
    pin_sc, barrel_sc = 0.28, 0.32
    zoom, look = 1.15, (0.68, 0.56)
    pin = dict(vis=0, nxy=PIN_POS, ang=1.5, sc=pin_sc, op=1.0)
    barrel = dict(vis=0, nxy=BARREL_POS, ang=1.0, sc=barrel_sc, op=1.0)
    bl = dict(vis=0, kind="ok", xy=(540, 1288), ang=-1.5, sc=0.86, op=0.0)
    texts = []
    end_mix = 0.0
    scrim = 0.0
    show_seal = True
    mismatch_flash = 0.0

    # ---- 0–4 hook: wider hasp, slam, punch to the number ----
    if t < 4.0:
        if t < 0.50:
            k = ease_out_cubic(seg(t, 0.00, 0.50))
            zoom = lerp(2.25, 2.55, k)
            look = (lerp(0.70, 0.76, k), 0.585)
        elif t < 1.45:
            k = ease_in_out_cubic(seg(t, 0.50, 1.45))
            zoom = lerp(2.55, 5.6, k)
            look = (lerp(0.76, 0.825, k), lerp(0.585, 0.575, k))
        else:
            k = ease_in_out_cubic(seg(t, 1.45, 3.4))
            zoom = lerp(5.6, 4.6, k)
            look = (0.825, lerp(0.575, 0.568, k))
        if t < 0.32:
            k = ease_out_expo(seg(t, 0.00, 0.28))
            pin = dict(
                vis=1,
                nxy=(lerp(0.28, PIN_POS[0], k), lerp(0.52, PIN_POS[1], k)),
                ang=lerp(-8, 1.5, k),
                sc=lerp(0.40, pin_sc, k),
                op=1.0,
            )
        else:
            bounce = math.sin(seg(t, 0.32, 0.55) * math.pi) * 0.006 * (1 - seg(t, 0.32, 0.55))
            pin = dict(
                vis=1,
                nxy=(PIN_POS[0] + bounce, PIN_POS[1]),
                ang=1.5,
                sc=pin_sc,
                op=1.0,
            )
        if t >= 0.36:
            k = ease_out_back(seg(t, 0.36, 1.05), s=1.25)
            barrel = dict(
                vis=1,
                nxy=(lerp(1.05, BARREL_POS[0], k), lerp(0.545, BARREL_POS[1], k)),
                ang=lerp(-10, 1.0, k),
                sc=lerp(0.46, barrel_sc, k),
                op=1.0,
            )
        scrim = 0.58 * ease_out_cubic(seg(t, 0.55, 1.15))
        if t >= 0.50:
            op = ease_out_cubic(seg(t, 0.50, 1.00)) * (1 - 0.2 * seg(t, 3.4, 4.0))
            texts.append(("Never open the doors", "hook", 1310, op, PAPER))
            texts.append(("until you check this number.", "hook2", 1378, op, PAPER))

    # ---- 4–6 title: pull back so the locked seal sits on the doors ----
    elif t < 6.0:
        k = ease_in_out_cubic(seg(t, 3.5 if t >= 3.5 else 4.0, 5.5))
        # continue pull from wherever the hook left us; from t=4 this is the settled pull
        k = ease_in_out_cubic(seg(t, 4.0, 5.55))
        zoom = lerp(4.6, 1.48, k)
        look = (lerp(0.825, 0.68, k), lerp(0.568, 0.58, k))
        pin = dict(vis=1, nxy=PIN_POS, ang=1.5, sc=pin_sc, op=1)
        barrel = dict(vis=1, nxy=BARREL_POS, ang=1.0, sc=barrel_sc, op=1)
        scrim = lerp(0.58, 0.40, k)
        op = ease_out_cubic(seg(t, 4.10, 4.55))
        texts.append(("The container seal", "title", 300, op, PAPER))

    # ---- 6–10 what it is: slide along the locked bolt ----
    elif t < 10.0:
        k = ease_in_out_cubic(seg(t, 6.0, 9.6))
        zoom = lerp(1.48, 2.15, k)
        look = (lerp(0.68, 0.78, k), 0.585)
        pin = dict(vis=1, nxy=PIN_POS, ang=1.5, sc=pin_sc, op=1)
        barrel = dict(vis=1, nxy=BARREL_POS, ang=1.0, sc=barrel_sc, op=1)
        scrim = 0.46
        op = ease_out_cubic(seg(t, 6.1, 6.6)) * (1 - seg(t, 9.6, 10.0) * 0.3)
        texts.append(("A one-time high-security bolt", "body", 300, op, PAPER))
        texts.append(("through the door hasp.", "body2", 368, op, PAPER))
        op2 = ease_out_cubic(seg(t, 7.6, 8.2)) * (1 - seg(t, 9.6, 10.0) * 0.3)
        texts.append(("Once locked, it should only", "body3", 1310, op2, PAPER))
        texts.append(("open by breaking.", "body4", 1378, op2, CYAN))

    # ---- 10–14 the check: B/L travels in below the visible seal ----
    elif t < 14.0:
        k = ease_in_out_cubic(seg(t, 10.0, 11.2))
        zoom = lerp(2.15, 1.72, k)
        # look below the keep so the seal sits in the upper half
        look = (lerp(0.78, 0.72, k), lerp(0.585, 0.66, k))
        pin = dict(vis=1, nxy=PIN_POS, ang=1.5, sc=pin_sc, op=1)
        barrel = dict(vis=1, nxy=BARREL_POS, ang=1.0, sc=barrel_sc, op=1)
        ck = ease_out_cubic(seg(t, 10.15, 11.20))
        bl = dict(
            vis=1, kind="ok",
            xy=(540, lerp(2100, 1288, ck)),
            ang=lerp(7, -1.2, ck),
            sc=lerp(1.02, 0.86, ck),
            op=ck,
        )
        scrim = 0.50
        op = ease_out_cubic(seg(t, 10.2, 10.8))
        texts.append(("The number on the seal must match", "body", 300, op, PAPER))
        texts.append(("the bill of lading.", "body2", 368, op, PAPER))

    # ---- 14–16 twist: mismatch — STOP ----
    elif t < 16.0:
        zoom, look = 1.72, (0.72, 0.66)
        pin = dict(vis=1, nxy=PIN_POS, ang=1.5, sc=pin_sc, op=1)
        barrel = dict(vis=1, nxy=BARREL_POS, ang=1.0, sc=barrel_sc, op=1)
        bl = dict(vis=1, kind="bad", xy=(540, 1288), ang=-1.2, sc=0.86, op=1)
        scrim = 0.56
        mismatch_flash = 1.0
        op = ease_out_cubic(seg(t, 14.05, 14.4))
        texts.append(("Mismatched, missing or already broken?", "body", 300, op, PAPER))
        texts.append(("Stop. Photograph before you unload.", "stop", 380, op, OXIDE))

    # ---- 16–18 tip: intact seal, photograph first ----
    elif t < 18.0:
        k = ease_in_out_cubic(seg(t, 16.0, 17.6))
        zoom = lerp(1.72, 1.85, k)
        look = (lerp(0.72, 0.76, k), lerp(0.66, 0.60, k))
        pin = dict(vis=1, nxy=PIN_POS, ang=1.5, sc=pin_sc, op=1)
        barrel = dict(vis=1, nxy=BARREL_POS, ang=1.0, sc=barrel_sc, op=1)
        ck = ease_in_out_cubic(seg(t, 16.0, 16.55))
        bl = dict(
            vis=1, kind="ok",
            xy=(540, lerp(1288, 2100, ck)),
            ang=lerp(-1.2, 6, ck),
            sc=0.86,
            op=1 - ck,
        )
        scrim = lerp(0.50, 0.42, k)
        op = ease_out_cubic(seg(t, 16.15, 16.6))
        texts.append(("Photograph the intact seal", "body", 300, op, PAPER))
        texts.append(("on the doors before you break it.", "body2", 368, op, PAPER))

    # ---- 18–22 end card ----
    else:
        k = ease_in_out_cubic(seg(t, 18.0, 19.15))
        end_mix = k
        zoom = lerp(1.85, 1.55, k)
        look = (lerp(0.76, 0.73, k), lerp(0.60, 0.68, k))
        pin = dict(vis=1, nxy=PIN_POS, ang=1.5, sc=pin_sc, op=1)
        barrel = dict(vis=1, nxy=BARREL_POS, ang=1.0, sc=barrel_sc, op=1)
        scrim = lerp(0.42, 0.0, k)
        op = ease_out_cubic(seg(t, 18.35, 19.0))
        texts.append(("Check the seal.", "end1", 1188, op, PAPER))
        texts.append(("Then open the doors.", "end2", 1276, op, PAPER))
        texts.append(("linkwinco.com", "url", 1372, op * 0.95, CYAN))

    return dict(
        t=t, zoom=zoom, look=look,
        pin=pin, barrel=barrel, bl=bl,
        texts=texts, end_mix=end_mix, scrim=scrim,
        mismatch_flash=mismatch_flash, show_seal=show_seal,
    )


def apply_scrim(im: Image.Image, amount: float) -> Image.Image:
    if amount <= 0.01:
        return im
    # Bottom gradient + a light top shade so type reads, photo still visible
    overlay = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    # bottom
    for i, y0, y1, a in (
        (0, 1080, 1920, 200),
        (1, 0, 430, 130),
    ):
        hgt = y1 - y0
        band = Image.new("L", (W, hgt), 0)
        bd = ImageDraw.Draw(band)
        for y in range(hgt):
            if i == 0:
                u = y / max(hgt - 1, 1)  # 0 at top of band → 1 at bottom
            else:
                u = 1 - y / max(hgt - 1, 1)
            bd.line((0, y, W, y), fill=int(a * amount * (u ** 1.35)))
        layer = Image.new("RGBA", im.size, (10, 12, 14, 0))
        layer.putalpha(Image.new("L", im.size, 0))
        layer.paste(Image.new("RGBA", (W, hgt), (8, 10, 12, 0)), (0, y0))
        # simpler: build a full L mask
    mask = Image.new("L", im.size, 0)
    md = ImageDraw.Draw(mask)
    # top shade
    for y in range(0, 440):
        u = 1 - y / 440
        md.line((0, y, W, y), fill=int(140 * amount * (u ** 1.4)))
    # bottom shade
    for y in range(1040, 1920):
        u = (y - 1040) / 880
        md.line((0, y, W, y), fill=int(210 * amount * (u ** 1.15)))
    shade = Image.new("RGBA", im.size, (8, 10, 12, 0))
    shade.putalpha(mask)
    if im.mode != "RGBA":
        im = im.convert("RGBA")
    im = Image.alpha_composite(im, shade)
    return im


def draw_texts(im: Image.Image, texts):
    if im.mode != "RGBA":
        im = im.convert("RGBA")
    layer = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for text, typ, y, op, color in texts:
        if op <= 0.02:
            continue
        if typ in ("title", "end1", "end2"):
            f = font(FONT_TEKTUR, 68 if typ != "title" else 72, 750)
        elif typ == "url":
            f = font(FONT_FIGTREE, 36, 600)
        elif typ == "stop":
            f = font(FONT_TEKTUR, 44, 750)
        elif typ in ("hook", "hook2"):
            f = font(FONT_TEKTUR, 42, 650)
        else:
            f = font(FONT_FIGTREE, 38, 560)
        # left-aligned in the safe column (clear of right Reels buttons)
        x = 80
        # drop shadow for legibility
        shadow_col = (0, 0, 0, int(180 * op))
        fill = tuple(list(color) + [int(255 * op)])
        # slight rise as it appears
        yy = int(y - (1 - ease_out_cubic(min(op * 1.4, 1))) * 16)
        if yy < SAFE_TOP:
            yy = SAFE_TOP
        if yy > SAFE_BOTTOM - 10:
            yy = SAFE_BOTTOM - 10
        d.text((x + 2, yy + 3), text, font=f, fill=shadow_col)
        d.text((x, yy), text, font=f, fill=fill)
    return Image.alpha_composite(im, layer)


def paste_logo(im: Image.Image, logo: Image.Image, t: float, end_mix: float):
    # Fade in 1.0–2.2 s, then persistent; 66% opacity, drop-shadow only
    fade = smoothstep(seg(t, 1.0, 2.2))
    if fade <= 0.01:
        return im
    op = 0.66 * fade
    # drop shadow
    sh = Image.new("RGBA", logo.size, (0, 0, 0, 0))
    a = logo.split()[-1].point(lambda p, o=op: int(p * o))
    marked = logo.copy()
    marked.putalpha(a)
    shadow_a = logo.split()[-1].point(lambda p, o=op: int(p * 0.55 * o))
    sh.putalpha(shadow_a)
    sh = sh.filter(ImageFilter.GaussianBlur(5))
    if im.mode != "RGBA":
        im = im.convert("RGBA")
    # 1 Dec lower-left grid: left 88, top 1478, seal height 50 (logo already sized)
    im.alpha_composite(sh, (88 - 2, 1478 + 3))
    im.alpha_composite(marked, (88, 1478))
    return im


def render_frame(t: float, spr: dict, subframe=False) -> Image.Image:
    s = scene(t)
    door = spr["door"]
    view, cam = camera_crop(door, s["zoom"], *s["look"])
    canvas = view.convert("RGBA")
    dsize = door.size

    # Objects in door space, converted to canvas pixels.
    # Scale: a "sc" of 1.0 means pin width ≈ 0.55 of the door width at zoom 1.
    # Multiply by zoom so the object stays physically sized as the camera moves.
    def obj_scale(sc):
        return sc * s["zoom"] * (W / 900.0)

    if s["pin"]["vis"]:
        cx, cy = to_canvas(*s["pin"]["nxy"], cam, dsize)
        paste_centered(
            canvas, spr["pin"], cx, cy,
            angle=s["pin"]["ang"], scale=obj_scale(s["pin"]["sc"]),
            opacity=s["pin"]["op"], shadow=True,
        )
    # Locking bar + keep sit in front of the pin, so the bolt reads as going through the hasp
    occ_rgba = spr["occluder"]
    left, top, vw, vh = cam
    box = (left, top, left + vw, top + vh)
    occ_view = occ_rgba.transform((W, H), Image.Transform.EXTENT, box, Image.Resampling.BICUBIC)
    canvas.alpha_composite(occ_view)
    if s["barrel"]["vis"]:
        cx, cy = to_canvas(*s["barrel"]["nxy"], cam, dsize)
        paste_centered(
            canvas, spr["barrel"], cx, cy,
            angle=s["barrel"]["ang"], scale=obj_scale(s["barrel"]["sc"]),
            opacity=s["barrel"]["op"], shadow=True,
        )

    # End plate: a graphite wash that keeps the locked seal as the hero object
    if s["end_mix"] > 0.01:
        wash = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        wd = ImageDraw.Draw(wash)
        # darker toward the type; keep the seal readable in the upper half
        for y in range(H):
            u = y / (H - 1)
            a = int((150 + 90 * (u ** 1.35)) * s["end_mix"])
            wd.line((0, y, W, y), fill=(*GRAPHITE, a))
        canvas = Image.alpha_composite(canvas, wash)
        if s["end_mix"] > 0.4:
            d = ImageDraw.Draw(canvas)
            a = int(210 * s["end_mix"])
            d.rectangle((80, 1140, 280, 1144), fill=(*CYAN, a))

    canvas = apply_scrim(canvas, s["scrim"] * (1 - s["end_mix"] * 0.85))

    if s["bl"]["vis"] and s["bl"]["op"] > 0.02:
        card = spr["bl_ok"] if s["bl"]["kind"] == "ok" else spr["bl_bad"]
        paste_centered(
            canvas, card, s["bl"]["xy"][0], s["bl"]["xy"][1],
            angle=s["bl"]["ang"], scale=s["bl"]["sc"],
            opacity=s["bl"]["op"], shadow=True,
        )

    canvas = draw_texts(canvas, s["texts"])
    canvas = paste_logo(canvas, spr["logo"], t, s["end_mix"])

    # Very fine grain, photometric, no banding
    if not subframe:
        arr = np.asarray(canvas.convert("RGB")).astype(np.float32)
        rng = np.random.RandomState(int(t * 1000) & 0xFFFFFFFF)
        grain = rng.normal(0, 2.2, arr.shape).astype(np.float32)
        arr = np.clip(arr + grain, 0, 255).astype(np.uint8)
        canvas = Image.fromarray(arr, "RGB")
    else:
        canvas = canvas.convert("RGB")
    return canvas


def render_with_motion_blur(t: float, dt: float, spr: dict, n=1) -> Image.Image:
    """Average n subframes when the pin/barrel/camera is moving fast."""
    s0 = scene(t)
    s1 = scene(min(t + dt, DURATION - 1e-4))
    # rough activity
    move = abs(s1["zoom"] - s0["zoom"]) * 8
    move += math.hypot(*(a - b for a, b in zip(s1["look"], s0["look"]))) * 40
    if s0["pin"]["vis"] and s1["pin"]["vis"]:
        move += math.hypot(*(a - b for a, b in zip(s0["pin"]["nxy"], s1["pin"]["nxy"]))) * 80
        move += abs(s0["pin"]["ang"] - s1["pin"]["ang"]) * 0.4
    if s0["barrel"]["vis"] and s1["barrel"]["vis"]:
        move += math.hypot(*(a - b for a, b in zip(s0["barrel"]["nxy"], s1["barrel"]["nxy"]))) * 80
    if s0["bl"]["vis"] and s1["bl"]["vis"]:
        move += math.hypot(*(a - b for a, b in zip(s0["bl"]["xy"], s1["bl"]["xy"]))) * 0.04
    samples = 1
    if move > 0.35:
        samples = 5
    elif move > 0.12:
        samples = 3
    if samples == 1:
        return render_frame(t, spr, subframe=False)
    acc = None
    for i in range(samples):
        tt = t + dt * (i / samples)
        fr = np.asarray(render_frame(tt, spr, subframe=True)).astype(np.float32)
        acc = fr if acc is None else acc + fr
    acc = acc / samples
    rng = np.random.RandomState(int(t * 1000) & 0xFFFFFFFF)
    acc = np.clip(acc + rng.normal(0, 2.2, acc.shape), 0, 255).astype(np.uint8)
    return Image.fromarray(acc, "RGB")




# ---------------------------------------------------------------------------
# Audio, encode, documentation
# ---------------------------------------------------------------------------
CAPTION = """Never open the doors until you check this number.

A high-security bolt seal is a one-time lock. The pin goes through the container door hasp, the barrel clicks on, and it should only come off by being broken. The number stamped on the seal has to match the number on the bill of lading — and the packing list.

If the seal is missing, already broken, or the numbers do not match, stop. Photograph the doors before anyone unloads.

Tip: photograph the intact seal on the doors before you break it. That picture is often the first thing an insurer or a claim file will ask for.

Need a China freight or sourcing plan? linkwinco.com

Music: "Ramp It Up" by Ahjay Stelino, Mixkit Stock Music Free License.

#ContainerSeal #OceanFreight #BillOfLading #Logistics #GlobalTrade #LinkWinTrading
"""


def mix_audio() -> Path:
    src = AUDIO / "ramp-it-up.mp3"
    meas = AUDIO / "loudnorm-meas.json"
    out = REEL / "audio-loud.m4a"
    fade_in = 0.08
    fade_out = 1.60
    fade_out_st = max(0.0, MUSIC_LEN - fade_out)
    # Pass 1
    cmd1 = [
        "ffmpeg", "-y", "-hide_banner", "-i", str(src),
        "-ss", f"{MUSIC_IN:.3f}", "-t", f"{MUSIC_LEN:.3f}",
        "-af",
        f"afade=t=in:st=0:d={fade_in},afade=t=out:st={fade_out_st:.3f}:d={fade_out},"
        f"loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json",
        "-f", "null", "-",
    ]
    p = subprocess.run(cmd1, capture_output=True, text=True)
    text = p.stderr or ""
    # last JSON object
    j0, j1 = text.rfind("{"), text.rfind("}")
    if j0 < 0 or j1 < 0:
        raise RuntimeError("loudnorm measure failed:\n" + text[-2000:])
    data = json.loads(text[j0:j1 + 1])
    meas.write_text(json.dumps(data, indent=2))
    measured = (
        f"loudnorm=I=-14:TP=-1.5:LRA=11:"
        f"measured_I={data['input_i']}:"
        f"measured_LRA={data['input_lra']}:"
        f"measured_TP={data['input_tp']}:"
        f"measured_thresh={data['input_thresh']}:"
        f"offset={data['target_offset']}:"
        f"linear=true:print_format=summary"
    )
    cmd2 = [
        "ffmpeg", "-y", "-hide_banner", "-i", str(src),
        "-ss", f"{MUSIC_IN:.3f}", "-t", f"{MUSIC_LEN:.3f}",
        "-af", f"afade=t=in:st=0:d={fade_in},afade=t=out:st={fade_out_st:.3f}:d={fade_out},{measured}",
        "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2",
        str(out),
    ]
    subprocess.run(cmd2, check=True, capture_output=True)
    return out, data


def measure_loudness(path: Path) -> dict:
    cmd = [
        "ffmpeg", "-hide_banner", "-i", str(path),
        "-af", "loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json",
        "-f", "null", "-",
    ]
    p = subprocess.run(cmd, capture_output=True, text=True)
    text = p.stderr or ""
    j0, j1 = text.rfind("{"), text.rfind("}")
    return json.loads(text[j0:j1 + 1])


def encode(audio: Path) -> tuple[Path, Path]:
    master = REEL / "2026-12-07-container-seal-en.mp4"
    story = REEL / "2026-12-07-container-seal-en-story.mp4"
    # 60 → 30 with 2-frame tmix, then high-quality H.264
    # frames are frame_XXXXXX.jpg at 60 fps
    vf = "tmix=frames=2:weights=1 1,fps=30,format=yuv420p"
    cmd = [
        "ffmpeg", "-y", "-hide_banner",
        "-framerate", "60", "-i", str(FRAMES / "frame_%05d.jpg"),
        "-i", str(audio),
        "-filter:v", vf,
        "-c:v", "libx264", "-preset", "slow", "-crf", "16",
        "-pix_fmt", "yuv420p", "-profile:v", "high",
        "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-ac", "2",
        "-movflags", "+faststart",
        "-shortest",
        str(master),
    ]
    subprocess.run(cmd, check=True)
    cmd_s = [
        "ffmpeg", "-y", "-hide_banner",
        "-i", str(master),
        "-c:v", "libx264", "-pix_fmt", "yuv420p",
        "-b:v", "5M", "-maxrate", "6M", "-bufsize", "10M", "-g", "30",
        "-c:a", "aac", "-b:a", "128k", "-ar", "44100",
        "-movflags", "+faststart",
        str(story),
    ]
    subprocess.run(cmd_s, check=True)
    return master, story


def write_cover(spr: dict) -> Path:
    # Strong frame: barrel number in register, hook typography on
    im = render_frame(2.35, spr)
    path = REEL / "2026-12-07-container-seal-en-cover.jpg"
    im.convert("RGB").save(path, quality=93, subsampling=0, optimize=True)
    return path


def write_previews(spr: dict, times=None):
    PREVIEW.mkdir(parents=True, exist_ok=True)
    times = times or [0.08, 0.45, 1.20, 4.6, 8.0, 12.0, 14.8, 16.8, 20.2]
    paths = []
    for i, t in enumerate(times, 1):
        im = render_with_motion_blur(t, 1 / 60, spr)
        p = PREVIEW / f"qc-{i:02d}-t{t:.2f}s.jpg"
        im.save(p, quality=90)
        paths.append(p)
        print(f"  preview {p.name}")
    return paths


def write_docs(loud: dict):
    (REEL / "caption.txt").write_text(CAPTION.strip() + "\n", encoding="utf-8")
    integ = float(loud.get("input_i", "nan"))
    tp = float(loud.get("input_tp", "nan"))
    lra = float(loud.get("input_lra", "nan"))
    track = f"""# Music for the 7 Dec 2026 daily Reel

- Track: Ramp It Up
- Artist: Ahjay Stelino
- Genre: Rhythmic underscore (Mixkit schema: “Rhythmic Undersc”)
- Tempo: 120.0 BPM (librosa beat_track on the used drop; bar = 2.000 s)
- Duration of source file: 1:42 (102.13 s), 256 kbps / 44.1 kHz stereo MP3
- Source: https://assets.mixkit.co/music/69/69.mp3
- Catalogue: listed on https://mixkit.co/free-stock-music/instrument/drums/ and https://mixkit.co/free-stock-music/tag/motivational/
- datePublished (Mixkit JSON-LD): 2020-01-28
- Licence: Mixkit Stock Music Free License
- Licence URL: https://mixkit.co/license/#musicFree
- Production: named Mixkit artist recording, encoded_by = Pro Tools, date = 2019-02 (human-produced studio recording). Not AI, MIDI, SoundFont, or script-generated.
- Segment: from 16.894 s (first downbeat of the energy drop), 11 bars × 2.000 s = 22.000 s
- Edit: 0.08 s fade-in, 1.60 s fade-out on the last bar, loudnorm target −14 LUFS integrated, true peak under −1 dBTP
- Finished file loudness (after AAC): {integ:.2f} LUFS integrated, true peak {tp:.2f} dBTP, LRA {lra:.2f} LU
- Distinct from the last 7: new artist (Ahjay Stelino); not swing jazz, not electronica, not ambient, not bass underscore, not electro-jazz, not cinematic Buckley, not funk. Tempo 120 BPM is adjacent to recent 115 / 123 tracks but the feel is a tight drum-led rhythmic underscore starting on a drop, not those earlier beds.
- Pages saved: mixkit-license.html, mixkit-drums-catalog.html, this file.
"""
    (AUDIO / "TRACK.md").write_text(track, encoding="utf-8")
    ready = f"""# READY — 7 Dec 2026 Reel (English)

- Title: The container seal — “Never open the doors until you check this number.”
- Art direction: Bolt Witness — industrial close-up film. A photographed high-security bolt (pin + barrel, Raj Patel, CC BY-SA 4.0) moves in space on a real container-door photograph (Biswarup Ganguly, CC BY 3.0): the pin slams through the hasp, the barrel locks on, the number comes into register, a bill-of-lading card travels into frame, then a mismatch stop and a photograph-first tip. Not a typographic grid, not primitive geometry, not Ken Burns still plates.
- Palette: graphite #0E1012 / zinc #E8E4DA / paper #F6F3EC / inspection cyan #00B3B8 / restrained oxide #B85A3A on STOP only. Not Harbour Wayfinding yellow, not Six Marks oxide-as-main, not Surrender Desk cream/oak.
- Fonts: Tektur 650–750 (headlines, hook, end line) + Figtree 560–600 (body and URL). New pairing; not Newsreader+Source Sans 3, Barlow Condensed, Outfit, Big Shoulders+Sora, Inter Tight, Fraunces+IBM Plex Mono, or Syne.
- Animation / transitions: physical object motion with cubic / expo / back easing (no linear moves); impact bounce on the slam; camera punch-in to the barrel number then a motivated pull-back and slide along the locked bolt; B/L card travels and settles; 60→30 fps 2-frame tmix plus subframe motion blur on fast moves; cuts on 120 BPM bars (0 / 4 / 6 / 10 / 14 / 16 / 18 / 22).
- Music: “Ramp It Up” by Ahjay Stelino, rhythmic underscore, 120 BPM, Mixkit https://assets.mixkit.co/music/69/69.mp3, Mixkit Stock Music Free License, from 16.894 s, 22.000 s, finished {integ:.2f} LUFS / {tp:.2f} dBTP.
- Length / structure: 22.00 s — hook slam + number (0–4) → title (4–6) → what it is (6–10) → the check (10–14) → twist / STOP (14–16) → photograph tip (16–18) → end card “Check the seal. Then open the doors.” (18–22).
- Logo: official tools/linkwin_mark.py signature, seal and wordmark both #F6F3EC, 66% opacity, drop-shadow only, no red seal and no red glow. 1 Dec lower-left grid (left 88 px, top 1478 px, --lw-sig-h 50 px). Fade-in 1.0–2.2 s, persistent, also on the end card.
- File paths:
  - Reel: posts/2026-12-07/reel/2026-12-07-container-seal-en.mp4
  - Story: posts/2026-12-07/reel/2026-12-07-container-seal-en-story.mp4
  - Cover: posts/2026-12-07/reel/2026-12-07-container-seal-en-cover.jpg
  - Caption: posts/2026-12-07/reel/caption.txt
  - Track notes: posts/2026-12-07/audio/TRACK.md
  - Preview frames: posts/2026-12-07/reel/preview/
  - Script: scripts/2026-12-07-reel.py
- Distinctness vs the last 7: industrial object-close-up on a real door (not Surrender Desk documents, Harbour Wayfinding signage, Six Marks draught plates, Sail Board split-flaps, Fibre Proof folio, or ship-deck live footage); cyan inspection accent on graphite/zinc (not oak/cream, signal yellow, or oxide-as-main); Tektur+Figtree; photographed bolt slam + lock + number register (not typographic grids or Ken Burns); Ahjay Stelino “Ramp It Up” at 120 BPM, 22 s (not 24.23 s swing, not Vastness, not New Bass 01, not Focus on Yourself, not Buckley).
"""
    (REEL / "READY.md").write_text(ready, encoding="utf-8")


def append_credits():
    path = ROOT / "photos" / "CREDITS.md"
    text = path.read_text(encoding="utf-8")
    block = """
- reel-bolt-seal-patel.png · Basic bolt seal and pull-tight security seal (product photograph; pin and barrel used as cut-out objects in the 7 Dec Reel) · Raj Patel · https://commons.wikimedia.org/wiki/File:Bolt-Seal-and-Security-Seal.png · CC BY-SA 4.0 · original 3776×1728 · added 2026-12-07 · used 2026-12-07 (Reel “Bolt Witness”)
- reel-container-door-kolkata-0360.jpg · Intermodal container door locking system, Kolkata, 3 February 2011 · Biswarup Ganguly · https://commons.wikimedia.org/wiki/File:Intermodal_Container_Door_Locking_System_-_Kolkata_2011-02-03_0360.JPG · CC BY 3.0 · original 2848×4288 · added 2026-12-07 · used 2026-12-07 (Reel “Bolt Witness”; 9:16 crop, cool zinc/graphite grade)
Music 2026-12-07 (Reel + Story): “Ramp It Up” by Ahjay Stelino (rhythmic underscore, 120 BPM), Mixkit https://assets.mixkit.co/music/69/69.mp3 · Mixkit Stock Music Free License https://mixkit.co/license/#musicFree (commercial social-media video use allowed; attribution not required, credited anyway) · human-produced Pro Tools recording, 256 kbps / 44.1 kHz stereo, Mixkit datePublished 2020-01-28 · segment from 16.894 s, 22.00 s, 0.08 s fade-in, 1.60 s fade-out, target −14 LUFS, TP < −1 dBTP · licence page saved at posts/2026-12-07/audio/mixkit-license.html
"""
    if "reel-bolt-seal-patel.png" not in text:
        path.write_text(text.rstrip() + "\n" + block, encoding="utf-8")


def render_all_frames(spr, only_stills=False):
    if only_stills:
        write_previews(spr)
        write_cover(spr)
        return
    if FRAMES.exists():
        shutil.rmtree(FRAMES)
    FRAMES.mkdir(parents=True)
    n = int(round(DURATION * FPS60))
    dt = 1 / FPS60
    for i in range(n):
        t = i / FPS60
        if t >= DURATION:
            break
        im = render_with_motion_blur(t, dt, spr)
        im.save(FRAMES / f"frame_{i:05d}.jpg", quality=92, optimize=False)
        if i % 60 == 0 or i == n - 1:
            print(f"  frame {i+1}/{n}  t={t:.2f}s")


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    only_stills = "--stills" in argv
    print("Bolt Witness — preparing assets")
    ASSETS.mkdir(parents=True, exist_ok=True)
    PREVIEW.mkdir(parents=True, exist_ok=True)
    AUDIO.mkdir(parents=True, exist_ok=True)
    spr = load_sprites()
    print("  door", spr["door"].size, "pin", spr["pin"].size, "barrel", spr["barrel"].size, "logo", spr["logo"].size)
    print("Rendering stills for QC")
    write_previews(spr)
    write_cover(spr)
    if only_stills:
        print("Stopped after stills (--stills).")
        return 0
    print("Mixing audio")
    audio, _meas = mix_audio()
    print("Rendering 60 fps frames")
    render_all_frames(spr, only_stills=False)
    print("Encoding master + story")
    master, story = encode(audio)
    loud = measure_loudness(master)
    print("Loudness", loud.get("input_i"), "LUFS  TP", loud.get("input_tp"))
    write_docs(loud)
    append_credits()
    print("Done.")
    print("  ", master)
    print("  ", story)
    return 0


if __name__ == "__main__":
    sys.exit(main())
