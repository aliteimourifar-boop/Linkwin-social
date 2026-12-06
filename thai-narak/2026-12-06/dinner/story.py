#!/usr/bin/env python3
"""Thai Narak Story — 2026-12-06 dinner — Cyanotype Wrap Plate.

Sunday dinner Story. Full-bleed 19th-century cyanotype botanical plate
(typography composited after). Not an authentic photograph, not photoreal,
not presented as a real Thai Narak dish, room, or staff.

Do not publish. Do not git commit/push. Do not call Windsor, GitHub,
or any social API. Do not edit content-log.md.
"""
from __future__ import annotations

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from fontTools.ttLib import TTCollection, TTFont
from fontTools.varLib import instancer

W, H = 1080, 1920
SAFE_TOP = 250
SAFE_MAIN_BOTTOM = 1450
SAFE_ALL_BOTTOM = 1570  # 1920 - 350

OUT = Path("/workspace/thai-narak-out/2026-12-06/dinner")
WORK = OUT / "work"
QC = OUT / "qc"

SRC = WORK / "plate-gen-v1.png"
# Source is 1536×2736 (near 9:16) with a worn cream paper edge.
# Exact 9:16 window inside the blue wash: 1404×2496, 1404*16 == 2496*9.
CROP = (65, 104, 1469, 2600)
assert (CROP[2] - CROP[0], CROP[3] - CROP[1]) == (1404, 2496)
assert 1404 * 16 == 2496 * 9

BODONI_ROMAN_VAR = (
    "/usr/share/fonts/truetype/sand-box/google/Bodoni Moda/"
    "BodoniModa-VariableFont_opsz,wght.ttf"
)
BODONI_ITALIC_VAR = (
    "/usr/share/fonts/truetype/sand-box/google/Bodoni Moda/"
    "BodoniModa-Italic-VariableFont_opsz,wght.ttf"
)
COMFORTAA_VAR = "/workspace/thai-narak-out/fonts/comfortaa/Comfortaa[wght].ttf"
NOTO_SERIF = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc"
NOTO_SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
NOTO_SC_INDEX = 2  # Simplified Chinese

# Pale cyan / paper-white that holds on Prussian. No gold.
INK = (232, 244, 248)        # #E8F4F8
INK_HOURS = (214, 230, 236)  # slightly softer mid-cyan
# Soft printed-in impression (darker Prussian, not black, not a drop shadow)
IMPRESSION = (8, 36, 64)

TEXT_H1 = "Minced pork,"
TEXT_H2 = "lettuce wraps."
TEXT_DISH = "甲抛肉碎（生菜包）"
TEXT_HOURS_EN = "DINNER 17:00–22:00"
TEXT_HOURS_ZH = "晚市"

FINAL_NAME = "story-2026-12-06-dinner-v1.jpg"

# Last 6 published, newest first, plus the ivory botanical sibling to avoid.
LAST6 = [
    ("12-06 L woodcut", "/workspace/thai-narak-out/2026-12-06/lunch/story-2026-12-06-lunch-v1.jpg"),
    ("12-05 D photo", "/workspace/thai-narak-out/2026-12-05/dinner/story-2026-12-05-dinner-v2.jpg"),
    ("12-05 L film", "/workspace/thai-narak-out/2026-12-05/lunch/story-2026-12-05-lunch-v1.jpg"),
    ("12-03 L photoreal", "/workspace/thai-narak-out/2026-12-03/lunch/story-2026-12-03-lunch-v2.jpg"),
    ("12-02 D graphic", "/workspace/thai-narak-out/2026-12-02/dinner/story-2026-12-02-dinner-v2.jpg"),
    ("12-02 L gouache", "/workspace/thai-narak-out/2026-12-02/lunch/story-2026-12-02-lunch-v1.jpg"),
]
SIBLING = (
    "11-30 L ivory (avoid)",
    "/workspace/thai-narak-out/2026-11-30/lunch/story-2026-11-30-lunch-v2.jpg",
)


def instance_var(src: str | Path, dest: Path, **axes) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.exists():
        dest.unlink()
    font = TTFont(str(src))
    instancer.instantiateVariableFont(font, axes).save(str(dest))
    return dest


def font(path: str | Path, size: int, index: int | None = None) -> ImageFont.FreeTypeFont:
    if index is None:
        return ImageFont.truetype(str(path), size)
    return ImageFont.truetype(str(path), size, index=index)


def cmap_of(path: str | Path, index: int | None = None):
    p = str(path)
    if p.lower().endswith(".ttc"):
        col = TTCollection(p)
        idx = 0 if index is None else index
        return col.fonts[idx].getBestCmap()
    kw = {} if index is None else {"fontNumber": index}
    return TTFont(p, **kw).getBestCmap()


def assert_cmap(path: str | Path, text: str, index: int | None = None, label: str = "") -> None:
    cmap = cmap_of(path, index)
    missing = [ch for ch in text if (not ch.isspace()) and ord(ch) not in cmap]
    if missing:
        raise SystemExit(f"CJK/cmap FAIL {label!r}: missing {missing!r} in {text!r}")
    print(f"  cmap OK  {label}: {text}")


def draw_tracked(draw: ImageDraw.ImageDraw, xy, text: str, fnt, fill, sp: float = 0) -> tuple[float, float]:
    x, y = xy
    for i, ch in enumerate(text):
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + (sp if i < len(text) - 1 else 0)
    return x, y


def measure_ink(size, painter) -> tuple[int, int, int, int]:
    mask = Image.new("L", size, 0)
    painter(ImageDraw.Draw(mask), 255)
    box = mask.getbbox()
    if box is None:
        raise SystemExit("measure_ink: nothing painted")
    return box


def load_fonts() -> dict:
    # Bodoni Moda opsz axis maxes at 96 (not 144). Use the high/display end.
    roman = instance_var(BODONI_ROMAN_VAR, WORK / "BodoniModa-opsz96-wght400.ttf", opsz=96, wght=400)
    italic = instance_var(BODONI_ITALIC_VAR, WORK / "BodoniModa-Italic-opsz96-wght400.ttf", opsz=96, wght=400)
    comfortaa = instance_var(COMFORTAA_VAR, WORK / "Comfortaa-500.ttf", wght=500)
    return {
        "h1": font(roman, 86),
        "h2": font(italic, 74),
        "dish": font(NOTO_SERIF, 32, index=NOTO_SC_INDEX),
        "hours_en": font(comfortaa, 21),
        "hours_zh": font(NOTO_SANS, 21, index=NOTO_SC_INDEX),
        "_roman_path": roman,
        "_italic_path": italic,
        "_comfortaa_path": comfortaa,
    }


def layout_pos(fonts: dict) -> dict:
    """Quiet left-aligned museum-plate caption in the upper safe band.

    Specimen leaf tip sits around y=554 after the crop/scale. All ink must
    clear that tip and stay inside y=250–1450 (upper lockup).
    """
    x = 96
    hours_en_sp = 1.8
    tmp = ImageDraw.Draw(Image.new("RGB", (W, H)))

    h2_bearing = tmp.textbbox((0, 0), TEXT_H2, font=fonts["h2"])[0]
    x_h2 = x - h2_bearing

    w_en_tr = 0.0
    for i, ch in enumerate(TEXT_HOURS_EN):
        w_en_tr += tmp.textlength(ch, font=fonts["hours_en"])
        if i < len(TEXT_HOURS_EN) - 1:
            w_en_tr += hours_en_sp
    gap_zh = 16
    x_hours_zh = x + w_en_tr + gap_zh

    def ink_at(y, painter):
        return measure_ink((W, H), lambda d, f: painter(d, f, y))

    h1_bear = ink_at(0, lambda d, f, y: d.text((x, y), TEXT_H1, font=fonts["h1"], fill=f))[1]
    h2_bear = ink_at(0, lambda d, f, y: d.text((x_h2, y), TEXT_H2, font=fonts["h2"], fill=f))[1]
    dish_bear = ink_at(0, lambda d, f, y: d.text((x, y), TEXT_DISH, font=fonts["dish"], fill=f))[1]
    hours_en_bear = ink_at(
        0,
        lambda d, f, y: draw_tracked(d, (x, y), TEXT_HOURS_EN, fonts["hours_en"], f, sp=hours_en_sp),
    )[1]

    # Pack by ink, not em-box. Start just under the safe top so the hours
    # keep a comfortable breath above the leaf tip (~y=554).
    y_h1_ink = 264
    y_h1 = y_h1_ink - h1_bear
    h1_ink = ink_at(y_h1, lambda d, f, y: d.text((x, y), TEXT_H1, font=fonts["h1"], fill=f))

    y_h2_ink = h1_ink[3] + 6
    y_h2 = y_h2_ink - h2_bear
    h2_ink = ink_at(y_h2, lambda d, f, y: d.text((x_h2, y), TEXT_H2, font=fonts["h2"], fill=f))

    y_dish_ink = h2_ink[3] + 18
    y_dish = y_dish_ink - dish_bear
    dish_ink = ink_at(y_dish, lambda d, f, y: d.text((x, y), TEXT_DISH, font=fonts["dish"], fill=f))

    y_hours_ink = dish_ink[3] + 20
    y_hours = y_hours_ink - hours_en_bear

    # Optical nudge: CJK 晚市 vs Comfortaa on the same y
    hours_zh_dy = 1

    return dict(
        x=x,
        x_h2=x_h2,
        hours_en_sp=hours_en_sp,
        y_h1=y_h1,
        y_h2=y_h2,
        y_dish=y_dish,
        y_hours=y_hours,
        x_hours_zh=x_hours_zh,
        hours_zh_dy=hours_zh_dy,
        w_en_tr=w_en_tr,
    )


def paint_lines(draw: ImageDraw.ImageDraw, fonts: dict, pos: dict, fill, fill_hours=None) -> None:
    if fill_hours is None:
        fill_hours = fill
    x = pos["x"]
    draw.text((x, pos["y_h1"]), TEXT_H1, font=fonts["h1"], fill=fill)
    draw.text((pos["x_h2"], pos["y_h2"]), TEXT_H2, font=fonts["h2"], fill=fill)
    draw.text((x, pos["y_dish"]), TEXT_DISH, font=fonts["dish"], fill=fill)
    draw_tracked(
        draw,
        (x, pos["y_hours"]),
        TEXT_HOURS_EN,
        fonts["hours_en"],
        fill_hours,
        sp=pos["hours_en_sp"],
    )
    draw.text(
        (pos["x_hours_zh"], pos["y_hours"] + pos["hours_zh_dy"]),
        TEXT_HOURS_ZH,
        font=fonts["hours_zh"],
        fill=fill_hours,
    )


def grade_cyanotype(im: Image.Image, strength: float = 0.74, darken: float = 0.80) -> Image.Image:
    """Shift the cropped plate toward deeper Prussian, keep print highlights."""
    a = np.asarray(im).astype(np.float32)
    luma = 0.299 * a[:, :, 0] + 0.587 * a[:, :, 1] + 0.114 * a[:, :, 2]
    t = np.clip(luma / 255.0, 0, 1)

    sh = np.array([10, 51, 84], np.float32)       # #0A3354
    mid = np.array([16, 58, 104], np.float32)     # near #0D3B66 / #123E6B
    hi = np.array([236, 247, 250], np.float32)    # pale cyan / paper-white

    x = t
    y = np.where(x < 0.55, (x / 0.55) ** 1.05 * (0.55 * darken), 0.0)
    y = np.where(
        x >= 0.55,
        (0.55 * darken) + (x - 0.55) / (1 - 0.55) * (0.97 - 0.55 * darken),
        y,
    )
    u = np.clip(y, 0, 1)
    m = 0.42
    lo = u[..., None] / m
    hi_t = (u[..., None] - m) / (1 - m)
    lut = np.where(
        u[..., None] <= m,
        sh + (mid - sh) * np.clip(lo, 0, 1),
        mid + (hi - mid) * np.clip(hi_t, 0, 1),
    )

    scale = np.where(t > 0.02, y / t, 1.0)
    scaled = np.clip(a * scale[..., None], 0, 255)
    blur = Image.fromarray(np.clip(scaled, 0, 255).astype(np.uint8)).filter(
        ImageFilter.GaussianBlur(8)
    )
    low = np.asarray(blur).astype(np.float32)
    detail = scaled - low
    mixed = low * (1 - strength) + lut * strength
    out = np.clip(mixed + detail, 0, 255)
    return Image.fromarray(out.astype(np.uint8))


def vignette_grain(im: Image.Image, amount: float = 0.16, grain: float = 3.2, seed: int = 7) -> Image.Image:
    """Soft edge burn (hides leftover scanned-print lightening) + fine chemical grain."""
    a = np.asarray(im).astype(np.float32)
    h, w, _ = a.shape
    yy, xx = np.mgrid[0:h, 0:w]
    nx = (xx - w / 2) / (w * 0.62)
    ny = (yy - h * 0.52) / (h * 0.62)
    r = np.sqrt(nx**2 + ny**2)
    v = np.clip((r - 0.55) / 0.85, 0, 1)
    v = v * v * (3 - 2 * v)
    prus = np.array([10, 51, 84], np.float32)
    a = a * (1 - v[..., None] * amount) + prus * (v[..., None] * amount * 0.35)
    sx = np.clip(1 - np.minimum(xx, w - 1 - xx) / 28, 0, 1) ** 1.4
    sy = np.clip(1 - np.minimum(yy, h - 1 - yy) / 36, 0, 1) ** 1.4
    edge = np.maximum(sx, sy)
    a = a * (1 - edge[..., None] * 0.18) + prus * (edge[..., None] * 0.10)
    rng = np.random.default_rng(seed)
    g = rng.normal(0, grain, (h, w)).astype(np.float32)
    luma = 0.299 * a[:, :, 0] + 0.587 * a[:, :, 1] + 0.114 * a[:, :, 2]
    g *= np.clip(0.35 + 0.8 * (luma / 255), 0.35, 1.0)
    a = np.clip(a + g[..., None], 0, 255)
    return Image.fromarray(a.astype(np.uint8))


def compose(base: Image.Image, fonts: dict, pos: dict) -> tuple[Image.Image, dict]:
    # Faint printed-in impression in darker Prussian — not a drop shadow, not a box.
    mask = Image.new("L", (W, H), 0)
    paint_lines(ImageDraw.Draw(mask), fonts, pos, 255)
    sh = mask.filter(ImageFilter.GaussianBlur(1.6))
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sm = Image.new("L", (W, H), 0)
    sm.paste(sh, (0, 1))
    layer.paste((*IMPRESSION, 56), (0, 0), sm)
    out = Image.alpha_composite(base.convert("RGBA"), layer)
    paint_lines(ImageDraw.Draw(out), fonts, pos, INK, fill_hours=INK_HOURS)
    out = out.convert("RGB")

    def one(painter):
        return measure_ink((W, H), painter)

    bboxes = {
        "h1": one(lambda d, f: d.text((pos["x"], pos["y_h1"]), TEXT_H1, font=fonts["h1"], fill=f)),
        "h2": one(
            lambda d, f: d.text((pos["x_h2"], pos["y_h2"]), TEXT_H2, font=fonts["h2"], fill=f)
        ),
        "dish": one(
            lambda d, f: d.text((pos["x"], pos["y_dish"]), TEXT_DISH, font=fonts["dish"], fill=f)
        ),
        "hours_en": one(
            lambda d, f: draw_tracked(
                d,
                (pos["x"], pos["y_hours"]),
                TEXT_HOURS_EN,
                fonts["hours_en"],
                f,
                sp=pos["hours_en_sp"],
            )
        ),
        "hours_zh": one(
            lambda d, f: d.text(
                (pos["x_hours_zh"], pos["y_hours"] + pos["hours_zh_dy"]),
                TEXT_HOURS_ZH,
                font=fonts["hours_zh"],
                fill=f,
            )
        ),
        "all": one(lambda d, f: paint_lines(d, fonts, pos, f)),
    }
    return out, bboxes


def bbox_ok(bboxes: dict) -> None:
    x0, y0, x1, y1 = bboxes["all"]
    print(f"text ink bbox: {bboxes['all']}  (w={x1-x0} h={y1-y0})")
    for k, b in bboxes.items():
        print(f"  {k:10s} {b}  y={b[1]}–{b[3]}")
    if y0 < SAFE_TOP:
        raise SystemExit(f"SAFE ZONE FAIL: text starts at y={y0} < {SAFE_TOP}")
    if y1 > SAFE_ALL_BOTTOM:
        raise SystemExit(f"SAFE ZONE FAIL: text ends at y={y1} > {SAFE_ALL_BOTTOM}")
    if y1 > SAFE_MAIN_BOTTOM:
        raise SystemExit(
            f"SAFE ZONE FAIL: upper lockup must end at y≤{SAFE_MAIN_BOTTOM}, got {y1}"
        )
    if y1 > 540:
        raise SystemExit(
            f"LAYOUT FAIL: type ends at y={y1}, too close to / over the leaf tip (~554)"
        )
    if x0 < 48 or x1 > W - 48:
        print(f"NOTE: text close to side edge x={x0}–{x1}")
    if "\u2013" not in TEXT_HOURS_EN:
        raise SystemExit("Hours must use an en dash (U+2013)")
    if "-" in TEXT_HOURS_EN:
        raise SystemExit("Hours contain a hyphen; use an en dash")


def contrast_report(im: Image.Image, bboxes: dict) -> None:
    arr = np.array(im)

    def cr(l1, l2):
        a, b = (l1 / 255 + 0.05), (l2 / 255 + 0.05)
        return max(a, b) / min(a, b)

    for name in ("h1", "h2", "dish", "hours_en", "hours_zh"):
        x0, y0, x1, y1 = bboxes[name]
        pad = 6
        xa, ya = max(0, x0 - pad), max(0, y0 - pad)
        xb, yb = min(W, x1 + pad), min(H, y1 + pad)
        block = arr[ya:yb, xa:xb]
        lum = 0.2126 * block[:, :, 0] + 0.7152 * block[:, :, 1] + 0.0722 * block[:, :, 2]
        # Pale type on Prussian ground
        typ = lum[lum > 160]
        bg = lum[lum < 120]
        if len(typ) and len(bg):
            print(
                f"contrast {name}: typ mean={typ.mean():.1f} bg mean={bg.mean():.1f} "
                f"ratio~{cr(typ.mean(), bg.mean()):.2f}  "
                f"worst~{cr(np.percentile(typ, 10), np.percentile(bg, 90)):.2f}"
            )
        else:
            print(f"contrast {name}: could not separate type/bg typ={len(typ)} bg={len(bg)}")


def cjk_crops(im: Image.Image, bboxes: dict) -> None:
    QC.mkdir(parents=True, exist_ok=True)

    def save_box(name, box, pad: int, scale2: bool = True):
        x0, y0, x1, y1 = box
        crop = im.crop((max(0, x0 - pad), max(0, y0 - pad), min(W, x1 + pad), min(H, y1 + pad)))
        p1 = QC / f"{name}-1x.png"
        crop.save(p1)
        if scale2:
            p2 = QC / f"{name}-2x.png"
            crop.resize((crop.width * 2, crop.height * 2), Image.Resampling.NEAREST).save(p2)
        print(f"crop {name}: ink={box} pad={pad} -> {p1.name}")

    save_box("cjk-dish", bboxes["dish"], pad=8)
    save_box("cjk-hours-zh", bboxes["hours_zh"], pad=6)
    save_box("cjk-dish-tight", bboxes["dish"], pad=4)
    save_box("cjk-hours-zh-tight", bboxes["hours_zh"], pad=3)

    h1h2 = (
        min(bboxes["h1"][0], bboxes["h2"][0]),
        min(bboxes["h1"][1], bboxes["h2"][1]),
        max(bboxes["h1"][2], bboxes["h2"][2]),
        max(bboxes["h1"][3], bboxes["h2"][3]),
    )
    save_box("en-headline", h1h2, pad=12)
    save_box("en-h1", bboxes["h1"], pad=8)
    save_box("en-h2", bboxes["h2"], pad=8)
    hours = (
        min(bboxes["hours_en"][0], bboxes["hours_zh"][0]),
        min(bboxes["hours_en"][1], bboxes["hours_zh"][1]),
        max(bboxes["hours_en"][2], bboxes["hours_zh"][2]),
        max(bboxes["hours_en"][3], bboxes["hours_zh"][3]),
    )
    save_box("hours", hours, pad=10)
    save_box("hours-en", bboxes["hours_en"], pad=6)
    save_box("lockup", bboxes["all"], pad=16)


def safe_zone_guide(final: Image.Image, ink, dest: Path) -> None:
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    od.rectangle((0, 0, W, SAFE_TOP), fill=(220, 40, 40, 70))
    od.rectangle((0, SAFE_ALL_BOTTOM, W, H), fill=(220, 40, 40, 70))
    od.rectangle((0, SAFE_MAIN_BOTTOM, W, SAFE_ALL_BOTTOM), fill=(220, 160, 40, 50))
    g = Image.alpha_composite(final.convert("RGBA"), ov).convert("RGB")
    d = ImageDraw.Draw(g)
    d.line((0, SAFE_TOP, W, SAFE_TOP), fill=(255, 80, 80), width=2)
    d.line((0, SAFE_MAIN_BOTTOM, W, SAFE_MAIN_BOTTOM), fill=(255, 200, 80), width=2)
    d.line((0, SAFE_ALL_BOTTOM, W, SAFE_ALL_BOTTOM), fill=(255, 80, 80), width=2)
    x0, y0, x1, y1 = ink
    d.rectangle((x0, y0, x1, y1), outline=(80, 220, 140), width=2)
    try:
        fnt = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 20)
    except Exception:
        fnt = ImageFont.load_default()
    d.text((16, SAFE_TOP + 8), f"safe top y={SAFE_TOP}", font=fnt, fill=(255, 200, 200))
    d.text((16, SAFE_MAIN_BOTTOM - 24), f"main bottom y={SAFE_MAIN_BOTTOM}", font=fnt, fill=(255, 230, 150))
    d.text((16, SAFE_ALL_BOTTOM + 8), f"all-text bottom y={SAFE_ALL_BOTTOM}", font=fnt, fill=(255, 200, 200))
    d.text((16, max(8, y0 - 22)), f"ink {ink}", font=fnt, fill=(160, 255, 180))
    g.save(dest, quality=90)
    print("safe-zone guide:", dest)


def contact_sheet(final: Path) -> Path:
    labels = [lab for lab, _ in LAST6] + [SIBLING[0], "12-06 D DRAFT"]
    paths = [p for _, p in LAST6] + [SIBLING[1], str(final)]
    for p in paths:
        if not Path(p).is_file():
            raise SystemExit(f"contact sheet missing: {p}")
    tw, th = 216, 384
    pad, cap = 14, 40
    cols = 8
    sheet = Image.new("RGB", (cols * (tw + pad) + pad, th + pad * 2 + cap), (22, 22, 22))
    d = ImageDraw.Draw(sheet)
    try:
        capf = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 12)
    except Exception:
        capf = ImageFont.load_default()
    for i, p in enumerate(paths):
        im = Image.open(p).convert("RGB").resize((tw, th), Image.Resampling.LANCZOS)
        x = pad + i * (tw + pad)
        y = pad
        sheet.paste(im, (x, y))
        d.text((x, y + th + 8), labels[i], font=capf, fill=(230, 230, 230))
    dest = QC / "contact-sheet-last6.jpg"
    sheet.save(dest, quality=90)
    print("contact sheet:", dest)
    return dest


def build_plate() -> Image.Image:
    src = Image.open(SRC).convert("RGB")
    if src.size != (1536, 2736):
        raise SystemExit(f"Unexpected source size {src.size}, expected 1536×2736")
    crop = src.crop(CROP)
    if crop.size != (1404, 2496):
        raise SystemExit(f"Unexpected crop size {crop.size}")
    im = crop.resize((W, H), Image.Resampling.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.1, percent=45, threshold=2))
    im = grade_cyanotype(im, strength=0.74, darken=0.80)
    im = vignette_grain(im)
    return im


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    WORK.mkdir(parents=True, exist_ok=True)
    QC.mkdir(parents=True, exist_ok=True)

    print("CJK / Latin cmap checks:")
    fonts = load_fonts()
    assert_cmap(NOTO_SERIF, TEXT_DISH, NOTO_SC_INDEX, "Noto Serif CJK SC Regular / 甲抛肉碎（生菜包）")
    assert_cmap(NOTO_SANS, TEXT_HOURS_ZH, NOTO_SC_INDEX, "Noto Sans CJK SC Regular / 晚市")
    assert_cmap(fonts["_roman_path"], TEXT_H1, label="Bodoni Moda roman opsz=96 wght=400")
    assert_cmap(fonts["_italic_path"], TEXT_H2, label="Bodoni Moda italic opsz=96 wght=400")
    assert_cmap(fonts["_comfortaa_path"], TEXT_HOURS_EN, label="Comfortaa Medium 500")

    pos = layout_pos(fonts)
    print("POS", {k: (round(v, 2) if isinstance(v, float) else v) for k, v in pos.items() if not k.startswith("_")})

    plate = build_plate()
    plate.save(WORK / "plate-1080x1920.jpg", "JPEG", quality=94, subsampling=0, optimize=True)
    print("wrote", WORK / "plate-1080x1920.jpg")

    im, bboxes = compose(plate, fonts, pos)
    bbox_ok(bboxes)
    contrast_report(im, bboxes)

    dest = OUT / FINAL_NAME
    im.save(dest, "JPEG", quality=90, subsampling=0, optimize=True)
    print("wrote", dest, im.size, dest.stat().st_size, "bytes")

    im.save(QC / "full-1080x1920.jpg", "JPEG", quality=90, subsampling=0, optimize=True)
    im.resize((216, 384), Image.Resampling.LANCZOS).save(QC / "thumb-216x384.jpg", quality=90)
    im.resize((216, 270), Image.Resampling.LANCZOS).save(QC / "thumb-216x270.jpg", quality=90)
    plate.save(QC / "plate-no-type.jpg", "JPEG", quality=94, subsampling=0, optimize=True)

    cjk_crops(im, bboxes)
    safe_zone_guide(im, bboxes["all"], QC / "safe-zone-guide.jpg")
    contact_sheet(dest)

    print("DONE")
    print("CROP", CROP)
    print("BBOXES", bboxes)
    print("FILE", dest, dest.stat().st_size)


if __name__ == "__main__":
    main()
