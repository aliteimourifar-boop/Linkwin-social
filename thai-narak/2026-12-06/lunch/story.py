#!/usr/bin/env python3
"""Thai Narak Story — 2026-12-06 lunch — Lime Woodcut Bowl.

Sunday lunch Story. Painterly woodcut / linocut plate (composition A),
bottom-heavy typography on the quieter hatched table. Not an authentic
photograph, not photoreal, not presented as a real Thai Narak dish.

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
SAFE_ALL_BOTTOM = 1570

OUT = Path("/workspace/thai-narak-out/2026-12-06/lunch")
WORK = OUT / "work"
QC = OUT / "qc"

SRC = WORK / "plate-A-source.jpg"
# Source plate is 720×1280 (already 9:16). Crop a little off the top
# (expendable steam curls) and a matching sliver from both sides so the
# window stays exact 9:16. This gives the hatched table a slightly more
# generous field for the bottom-heavy lockup. The wooden bowl rim is
# not clipped.
# 693 × 1232; 693 * 16 == 1232 * 9.
CROP = (13, 48, 706, 1280)
assert (CROP[2] - CROP[0], CROP[3] - CROP[1]) == (693, 1232)
assert 693 * 16 == 1232 * 9

FONT_DIR = Path("/workspace/thai-narak-out/fonts")
DM_ROMAN = FONT_DIR / "dmserifdisplay/DMSerifDisplay-Regular.ttf"
DM_ITALIC = FONT_DIR / "dmserifdisplay/DMSerifDisplay-Italic.ttf"
OSWALD_VAR = FONT_DIR / "oswald/Oswald[wght].ttf"
NOTO_SERIF = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc"
NOTO_SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
NOTO_SC_INDEX = 2  # Simplified Chinese

# Deep warm teak / forest ink — not gold, not cream-on-dark
INK = (28, 24, 16)          # #1C1810
INK_HOURS = (40, 36, 28)    # quieter related teak
SHADOW = (20, 16, 10)

TEXT_EYE = "今日推荐"
TEXT_H1 = "Green curry,"
TEXT_H2 = "for Sunday."
TEXT_DISH = "青咖喱鸡"
TEXT_HOURS_EN = "LUNCH 11:00–15:00"
TEXT_HOURS_ZH = "午市"

FINAL_NAME = "story-2026-12-06-lunch-v1.jpg"

LAST6 = [
    ("12-05 D photo", "/workspace/thai-narak-out/2026-12-05/dinner/story-2026-12-05-dinner-v2.jpg"),
    ("12-05 L film", "/workspace/thai-narak-out/2026-12-05/lunch/story-2026-12-05-lunch-v1.jpg"),
    ("12-03 L photoreal", "/workspace/thai-narak-out/2026-12-03/lunch/story-2026-12-03-lunch-v2.jpg"),
    ("12-02 D graphic", "/workspace/thai-narak-out/2026-12-02/dinner/story-2026-12-02-dinner-v2.jpg"),
    ("12-02 L gouache", "/workspace/thai-narak-out/2026-12-02/lunch/story-2026-12-02-lunch-v1.jpg"),
    ("12-01 D motion", "/workspace/thai-narak-out/2026-12-01/dinner/story-2026-12-01-dinner-v2.jpg"),
]


def instance_var(src: Path, dest: Path, **axes) -> Path:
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
        raise SystemExit(f"CJK/cmap FAIL {label!r}: missing {missing} in {text!r}")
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
    oswald_500 = instance_var(OSWALD_VAR, WORK / "Oswald-500.ttf", wght=500)
    return {
        "eye": font(NOTO_SERIF, 32, index=NOTO_SC_INDEX),
        "h1": font(DM_ROMAN, 74),
        "h2": font(DM_ITALIC, 62),
        "dish": font(NOTO_SERIF, 34, index=NOTO_SC_INDEX),
        "hours_en": font(oswald_500, 22),
        "hours_zh": font(NOTO_SANS, 22, index=NOTO_SC_INDEX),
    }


def layout_pos(fonts: dict) -> dict:
    """Bottom-heavy lockup on the quieter hatched table, left spine.

    今日推荐 sits in the open left wedge beside the bowl. The English
    couplet starts just under the wooden bowl's lowest point so
    “Green curry,” does not run into the bowl wall. 青咖喱鸡 follows
    immediately; it may tick a little into the 1450–1570 info zone
    so the couplet can clear the bowl. Hours rest on the lighter hatch.
    """
    x = 96
    eye_sp = 5
    tmp = ImageDraw.Draw(Image.new("RGB", (W, H)))

    # Italic "f" has a negative left bearing; shift the pen so the
    # leftmost ink of “for Sunday.” shares a spine with “Green curry,”.
    h2_bearing = tmp.textbbox((0, 0), TEXT_H2, font=fonts["h2"])[0]
    x_h2 = x - h2_bearing

    w_en = tmp.textlength(TEXT_HOURS_EN, font=fonts["hours_en"])
    hours_en_sp = 1.2
    # width with tracking
    w_en_tr = 0.0
    for i, ch in enumerate(TEXT_HOURS_EN):
        w_en_tr += tmp.textlength(ch, font=fonts["hours_en"])
        if i < len(TEXT_HOURS_EN) - 1:
            w_en_tr += hours_en_sp
    w_zh = tmp.textlength(TEXT_HOURS_ZH, font=fonts["hours_zh"])
    gap_zh = 16
    x_hours_zh = x + w_en_tr + gap_zh

    def ink_at(y, painter):
        # painter(draw, fill, y) — return ink box at this y
        return measure_ink((W, H), lambda d, f: painter(d, f, y))

    # Top bearings: ink top minus pen y, measured at y=0
    eye_bear = ink_at(0, lambda d, f, y: draw_tracked(d, (x, y), TEXT_EYE, fonts["eye"], f, sp=eye_sp))[1]
    h1_bear = ink_at(0, lambda d, f, y: d.text((x, y), TEXT_H1, font=fonts["h1"], fill=f))[1]
    h2_bear = ink_at(0, lambda d, f, y: d.text((x_h2, y), TEXT_H2, font=fonts["h2"], fill=f))[1]
    dish_bear = ink_at(0, lambda d, f, y: d.text((x, y), TEXT_DISH, font=fonts["dish"], fill=f))[1]
    hours_en_bear = ink_at(
        0,
        lambda d, f, y: draw_tracked(d, (x, y), TEXT_HOURS_EN, fonts["hours_en"], f, sp=hours_en_sp),
    )[1]

    # Pack by ink, not em-box.
    # Wooden bowl's lowest point is ~y=1288–1300 after this crop
    # (the curry surface ends earlier; the outer wall hangs lower).
    # 今日推荐 lives in the left table wedge; the couplet starts just
    # under the bowl so “curry,” stays on the hatch, not on the wood.
    y_eye_ink = 1188
    y_eye = y_eye_ink - eye_bear

    eye_ink = ink_at(y_eye, lambda d, f, y: draw_tracked(d, (x, y), TEXT_EYE, fonts["eye"], f, sp=eye_sp))
    y_h1_ink = 1296
    y_h1 = y_h1_ink - h1_bear
    h1_ink = ink_at(y_h1, lambda d, f, y: d.text((x, y), TEXT_H1, font=fonts["h1"], fill=f))

    y_h2_ink = h1_ink[3] + 6
    y_h2 = y_h2_ink - h2_bear
    h2_ink = ink_at(y_h2, lambda d, f, y: d.text((x_h2, y), TEXT_H2, font=fonts["h2"], fill=f))

    y_dish_ink = h2_ink[3] + 14
    y_dish = y_dish_ink - dish_bear
    dish_ink = ink_at(y_dish, lambda d, f, y: d.text((x, y), TEXT_DISH, font=fonts["dish"], fill=f))

    # Hours sit a breath lower, on the lighter hatch, in the info zone
    y_hours_ink = max(dish_ink[3] + 26, 1474)
    y_hours = y_hours_ink - hours_en_bear

    # Optical nudge: CJK 午市 vs Oswald on the same y
    hours_zh_dy = 1

    pos = dict(
        x=x,
        x_h2=x_h2,
        eye_sp=eye_sp,
        hours_en_sp=hours_en_sp,
        y_eye=y_eye,
        y_h1=y_h1,
        y_h2=y_h2,
        y_dish=y_dish,
        y_hours=y_hours,
        x_hours_zh=x_hours_zh,
        hours_zh_dy=hours_zh_dy,
        w_en_tr=w_en_tr,
        w_zh=w_zh,
    )
    return pos


def paint_lines(draw: ImageDraw.ImageDraw, fonts: dict, pos: dict, fill, fill_hours=None) -> None:
    if fill_hours is None:
        fill_hours = fill
    x = pos["x"]
    draw_tracked(draw, (x, pos["y_eye"]), TEXT_EYE, fonts["eye"], fill, sp=pos["eye_sp"])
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


def soft_local_dodge(base: Image.Image, ink_box: tuple[int, int, int, int]) -> Image.Image:
    """Almost-invisible warm lift under the lockup. No box, no panel."""
    x0, y0, x1, y1 = ink_box
    pad_x, pad_y = 36, 28
    xa, ya = max(0, x0 - pad_x), max(0, y0 - pad_y)
    xb, yb = min(W, x1 + pad_x), min(H, y1 + pad_y)
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    md.rectangle((xa, ya, xb, yb), fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(28))
    # Very low opacity — just enough to open the darker hatch strokes
    mask = mask.point(lambda p: int(p * 0.16))
    warm = Image.new("RGB", (W, H), (236, 220, 186))
    return Image.composite(warm, base, mask)


def compose(base: Image.Image, fonts: dict, pos: dict) -> tuple[Image.Image, dict]:
    # Measure ink first so the dodge can hug the lockup, not a hard rectangle
    ink_all = measure_ink((W, H), lambda d, f: paint_lines(d, fonts, pos, f))
    im = soft_local_dodge(base, ink_all)

    # Faint letterpress impression (offset 1,2) — stamped into the wood, not a drop shadow
    mask = Image.new("L", (W, H), 0)
    paint_lines(ImageDraw.Draw(mask), fonts, pos, 255)
    sh = mask.filter(ImageFilter.GaussianBlur(2.4))
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sm = Image.new("L", (W, H), 0)
    sm.paste(sh, (1, 2))
    layer.paste((*SHADOW, 48), (0, 0), sm)
    out = Image.alpha_composite(im.convert("RGBA"), layer)
    paint_lines(ImageDraw.Draw(out), fonts, pos, INK, fill_hours=INK_HOURS)
    out = out.convert("RGB")

    def one(painter):
        return measure_ink((W, H), painter)

    bboxes = {
        "eye": one(
            lambda d, f: draw_tracked(
                d, (pos["x"], pos["y_eye"]), TEXT_EYE, fonts["eye"], f, sp=pos["eye_sp"]
            )
        ),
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
        print(f"NOTE: text extends into info-line zone ({SAFE_MAIN_BOTTOM}–{SAFE_ALL_BOTTOM})")
    if x0 < 48 or x1 > W - 48:
        print(f"NOTE: text close to side edge x={x0}–{x1}")
    for key in ("eye", "h1", "h2"):
        if bboxes[key][3] > SAFE_MAIN_BOTTOM:
            raise SystemExit(f"SAFE ZONE FAIL: {key} ends at {bboxes[key][3]} > {SAFE_MAIN_BOTTOM}")
    if bboxes["dish"][3] > SAFE_MAIN_BOTTOM:
        print(
            f"NOTE: 青咖喱鸡 ends at y={bboxes['dish'][3]} > {SAFE_MAIN_BOTTOM} "
            "(info zone). Allowed so the English couplet can clear the bowl wall."
        )
    if "\u2013" not in TEXT_HOURS_EN:
        raise SystemExit("Hours must use an en dash (U+2013)")
    if "-" in TEXT_HOURS_EN:
        raise SystemExit("Hours contain a hyphen; use an en dash")


def contrast_report(im: Image.Image, bboxes: dict) -> None:
    arr = np.array(im)
    for name in ("eye", "h1", "h2", "dish", "hours_en", "hours_zh"):
        x0, y0, x1, y1 = bboxes[name]
        pad = 6
        xa, ya = max(0, x0 - pad), max(0, y0 - pad)
        xb, yb = min(W, x1 + pad), min(H, y1 + pad)
        block = arr[ya:yb, xa:xb]
        lum = 0.2126 * block[:, :, 0] + 0.7152 * block[:, :, 1] + 0.0722 * block[:, :, 2]
        typ = lum[lum < 55]
        bg = lum[lum > 90]

        def cr(l1, l2):
            a, b = (l1 / 255 + 0.05), (l2 / 255 + 0.05)
            return max(a, b) / min(a, b)

        if len(typ) and len(bg):
            print(
                f"contrast {name}: typ mean={typ.mean():.1f} bg mean={bg.mean():.1f} "
                f"ratio~{cr(typ.mean(), bg.mean()):.2f}  "
                f"worst~{cr(np.percentile(typ, 90), np.percentile(bg, 10)):.2f}"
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

    # Tight 1× / 2× CJK as required
    save_box("cjk-eye", bboxes["eye"], pad=8)
    save_box("cjk-dish", bboxes["dish"], pad=8)
    save_box("cjk-hours-zh", bboxes["hours_zh"], pad=6)
    save_box("cjk-eye-tight", bboxes["eye"], pad=4)
    save_box("cjk-dish-tight", bboxes["dish"], pad=4)
    save_box("cjk-hours-zh-tight", bboxes["hours_zh"], pad=3)

    # English headline and hours at 2× (and 1× for completeness)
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
    labels = [lab for lab, _ in LAST6] + ["12-06 L DRAFT"]
    paths = [p for _, p in LAST6] + [str(final)]
    for p in paths:
        if not Path(p).is_file():
            raise SystemExit(f"contact sheet missing: {p}")
    tw, th = 216, 384
    pad, cap = 14, 36
    cols = 7
    sheet = Image.new("RGB", (cols * (tw + pad) + pad, th + pad * 2 + cap), (22, 22, 22))
    d = ImageDraw.Draw(sheet)
    try:
        capf = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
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
    if src.size != (720, 1280):
        raise SystemExit(f"Unexpected source size {src.size}, expected 720×1280")
    crop = src.crop(CROP)
    if crop.size != (693, 1232):
        raise SystemExit(f"Unexpected crop size {crop.size}")
    im = crop.resize((W, H), Image.Resampling.LANCZOS)
    # Gentle sharpen — ~1.56× from the cropped plate; keep the woodcut tooth
    im = im.filter(ImageFilter.UnsharpMask(radius=1.1, percent=48, threshold=2))
    return im


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    WORK.mkdir(parents=True, exist_ok=True)
    QC.mkdir(parents=True, exist_ok=True)

    print("CJK / Latin cmap checks:")
    assert_cmap(NOTO_SERIF, TEXT_EYE, NOTO_SC_INDEX, "Noto Serif CJK SC Regular / 今日推荐")
    assert_cmap(NOTO_SERIF, TEXT_DISH, NOTO_SC_INDEX, "Noto Serif CJK SC Regular / 青咖喱鸡")
    assert_cmap(NOTO_SANS, TEXT_HOURS_ZH, NOTO_SC_INDEX, "Noto Sans CJK SC Regular / 午市")
    for path, label, sample in (
        (DM_ROMAN, "DM Serif Display Regular", TEXT_H1),
        (DM_ITALIC, "DM Serif Display Italic", TEXT_H2),
        (OSWALD_VAR, "Oswald var", TEXT_HOURS_EN),
    ):
        assert_cmap(path, sample, label=label)

    fonts = load_fonts()
    pos = layout_pos(fonts)
    print("POS", {k: (round(v, 2) if isinstance(v, float) else v) for k, v in pos.items()})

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


if __name__ == "__main__":
    main()
