#!/usr/bin/env python3
"""Thai Narak Story — 2026-12-05 dinner — Set Table Portrait.

Authentic owner photograph (interior-dining-room-wide-01.jpg), intimate
9:16 crop of a dressed table against the rattan-disc wall, warm dinner
grade, quiet place-card typography in dark teak on the cream wall.

Do not publish. Do not git commit/push. Do not call Windsor, GitHub,
or any social API. Do not edit content-log.md.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from fontTools.ttLib import TTFont, TTCollection
from fontTools.varLib import instancer

sys.path.insert(0, "/workspace/tn-run/rd")
from dlib import grade  # noqa: E402

W, H = 1080, 1920
SAFE_TOP = 250
SAFE_MAIN_BOTTOM = 1450
SAFE_ALL_BOTTOM = 1570

OUT = Path("/workspace/thai-narak-out/2026-12-05/dinner")
WORK = OUT / "work"
QC = OUT / "qc"

SRC = (
    "/cursor/stores/store-71c2a87a-216e-4174-bacc-f3ef6c2eaf39/"
    "thai-narak/assets/owner-photos/interior-dining-room-wide-01.jpg"
)
# Exact 9:16 window (1872×3328) inside the clean zone between the two
# dancer plaques. Shifted down from the brief's starting suggestion so
# the plate-shelf rail stays intact, the messy thatch clip is dropped,
# and foreground chair legs are as complete as the source allows.
CROP = (480, 672, 2352, 4000)  # left, top, right, bottom
assert (CROP[2] - CROP[0], CROP[3] - CROP[1]) == (1872, 3328)
assert 1872 * 16 == 3328 * 9

FONT_DIR = Path("/workspace/thai-narak-out/fonts")
SERIF_ROMAN = FONT_DIR / "instrumentserif/InstrumentSerif-Regular.ttf"
SERIF_ITALIC = FONT_DIR / "instrumentserif/InstrumentSerif-Italic.ttf"
SPACE_VAR = FONT_DIR / "spacegrotesk/SpaceGrotesk[wght].ttf"
NOTO_SERIF = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc"
NOTO_SANS = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
NOTO_SC_INDEX = 2  # Simplified Chinese

# Dark teak / ink — not gold, not cream-on-dark
INK = (28, 20, 16)
SHADOW = (28, 18, 12)

TEXT_H1 = "Saturday,"
TEXT_H2 = "at the table."
TEXT_CN = "周六晚市，来坐一坐"
TEXT_HOURS_EN = "DINNER 17:00–22:00"
TEXT_HOURS_ZH = "晚市"
TEXT_METRO = "地铁1号线 西门口站"

# Warm dinner / dusk grade of the real photograph. Not Night Lacquer,
# not a heavy Instagram orange, not a colour-field overlay.
GRADE_KW = dict(
    exposure=0.98,
    lift=6,
    contrast=0.26,
    sat=1.00,
    warm=1.18,
    vignette=0.10,
    grain=3.0,
    seed=5,
    gamma=1.03,
)

FINAL_NAME = "story-2026-12-05-dinner-v2.jpg"

LAST6 = [
    ("12-05 L motion", "/workspace/thai-narak-out/2026-12-05/lunch/story-2026-12-05-lunch-v1.jpg"),
    ("12-03 L photoreal", "/workspace/thai-narak-out/2026-12-03/lunch/story-2026-12-03-lunch-v2.jpg"),
    ("12-02 D graphic", "/workspace/thai-narak-out/2026-12-02/dinner/story-2026-12-02-dinner-v2.jpg"),
    ("12-02 L painterly", "/workspace/thai-narak-out/2026-12-02/lunch/story-2026-12-02-lunch-v1.jpg"),
    ("12-01 D motion", "/workspace/thai-narak-out/2026-12-01/dinner/story-2026-12-01-dinner-v2.jpg"),
    ("12-01 L graphic", "/workspace/thai-narak-out/2026-12-01/lunch/story-2026-12-01-lunch-v1.jpg"),
]
PHOTO_COMPARE = (
    "11-30 D photo",
    "/workspace/thai-narak-out/2026-11-30/dinner/story-2026-11-30-dinner-v2.jpg",
)


def instance_var(src: Path, dest: Path, **axes) -> Path:
    dest.parent.mkdir(parents=True, exist_ok=True)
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


def measure_ink(size, painter) -> tuple[int, int, int, int]:
    mask = Image.new("L", size, 0)
    painter(ImageDraw.Draw(mask), 255)
    box = mask.getbbox()
    if box is None:
        raise SystemExit("measure_ink: nothing painted")
    return box


def load_fonts() -> dict:
    sg500 = instance_var(SPACE_VAR, WORK / "SpaceGrotesk-500.ttf", wght=500)
    return {
        "h1": font(SERIF_ROMAN, 58),
        "h2": font(SERIF_ITALIC, 54),
        "cn": font(NOTO_SERIF, 28, index=NOTO_SC_INDEX),
        "hours_en": font(sg500, 16),
        "hours_zh": font(NOTO_SANS, 16, index=NOTO_SC_INDEX),
        "metro": font(NOTO_SANS, 16, index=NOTO_SC_INDEX),
    }


def layout_pos(fonts: dict) -> dict:
    """Place-card lockup designed for this photograph.

    English couplet sits in the open cream above the rattan discs,
    just to the right of the left pendant. Chinese invitation + hours
    and metro rest on the cove-light ledge below the discs. Same left
    spine; the wall ornament is the pause between the two groups.
    """
    x = 176
    # Measure a dummy draw for widths
    tmp = ImageDraw.Draw(Image.new("RGB", (W, H)))
    w_h1 = tmp.textlength(TEXT_H1, font=fonts["h1"])
    w_h2 = tmp.textlength(TEXT_H2, font=fonts["h2"])
    w_cn = tmp.textlength(TEXT_CN, font=fonts["cn"])
    w_en = tmp.textlength(TEXT_HOURS_EN, font=fonts["hours_en"])
    w_zh = tmp.textlength(TEXT_HOURS_ZH, font=fonts["hours_zh"])
    gap_zh = 10
    gap_metro = 24
    x_hours_zh = x + w_en + gap_zh
    x_metro = x_hours_zh + w_zh + gap_metro

    pos = dict(
        x=x,
        y_h1=399,
        y_h2=457,
        y_cn=766,
        y_meta=804,
        x_hours_zh=x_hours_zh,
        x_metro=x_metro,
        w_h1=w_h1,
        w_h2=w_h2,
        w_cn=w_cn,
        w_en=w_en,
        w_zh=w_zh,
    )
    # Safety: italic must stay left of the blue-eye disc (~x 420, y 488)
    # and finish above the small left disc (~x 320, y 518).
    if x + w_h2 > 410:
        raise SystemExit(f"H2 too wide, would approach disc: end={x+w_h2:.1f}")
    return pos


def paint_lines(draw: ImageDraw.ImageDraw, fonts: dict, pos: dict, fill) -> None:
    x = pos["x"]
    draw.text((x, pos["y_h1"]), TEXT_H1, font=fonts["h1"], fill=fill)
    draw.text((x, pos["y_h2"]), TEXT_H2, font=fonts["h2"], fill=fill)
    draw.text((x, pos["y_cn"]), TEXT_CN, font=fonts["cn"], fill=fill)
    draw.text((x, pos["y_meta"]), TEXT_HOURS_EN, font=fonts["hours_en"], fill=fill)
    # Optical nudge: CJK sits a hair high vs Space Grotesk on the same y
    draw.text((pos["x_hours_zh"], pos["y_meta"] + 1), TEXT_HOURS_ZH, font=fonts["hours_zh"], fill=fill)
    draw.text((pos["x_metro"], pos["y_meta"] + 1), TEXT_METRO, font=fonts["metro"], fill=fill)


def compose(base: Image.Image, fonts: dict, pos: dict) -> tuple[Image.Image, dict]:
    """Soft natural shadow, then ink. No box, pill, stroke or bar."""
    mask = Image.new("L", (W, H), 0)
    paint_lines(ImageDraw.Draw(mask), fonts, pos, 255)
    sh = mask.filter(ImageFilter.GaussianBlur(6))
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sm = Image.new("L", (W, H), 0)
    sm.paste(sh, (1, 2))
    layer.paste((*SHADOW, 58), (0, 0), sm)
    out = Image.alpha_composite(base.convert("RGBA"), layer)
    paint_lines(ImageDraw.Draw(out), fonts, pos, INK)
    out = out.convert("RGB")

    # Per-line ink bboxes (the glyphs themselves, not the shadow)
    def one(painter):
        return measure_ink((W, H), painter)

    bboxes = {
        "h1": one(lambda d, f: d.text((pos["x"], pos["y_h1"]), TEXT_H1, font=fonts["h1"], fill=f)),
        "h2": one(lambda d, f: d.text((pos["x"], pos["y_h2"]), TEXT_H2, font=fonts["h2"], fill=f)),
        "cn": one(lambda d, f: d.text((pos["x"], pos["y_cn"]), TEXT_CN, font=fonts["cn"], fill=f)),
        "hours_en": one(
            lambda d, f: d.text((pos["x"], pos["y_meta"]), TEXT_HOURS_EN, font=fonts["hours_en"], fill=f)
        ),
        "hours_zh": one(
            lambda d, f: d.text(
                (pos["x_hours_zh"], pos["y_meta"] + 1), TEXT_HOURS_ZH, font=fonts["hours_zh"], fill=f
            )
        ),
        "metro": one(
            lambda d, f: d.text(
                (pos["x_metro"], pos["y_meta"] + 1), TEXT_METRO, font=fonts["metro"], fill=f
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
    # Headline / Chinese should stay in the main band
    for key in ("h1", "h2", "cn"):
        if bboxes[key][3] > SAFE_MAIN_BOTTOM:
            raise SystemExit(f"SAFE ZONE FAIL: {key} ends at {bboxes[key][3]} > {SAFE_MAIN_BOTTOM}")
    # Confirm en dash, not hyphen
    if "\u2013" not in TEXT_HOURS_EN:
        raise SystemExit("Hours must use an en dash (U+2013)")
    if "-" in TEXT_HOURS_EN:
        raise SystemExit("Hours contain a hyphen; use an en dash")


def contrast_report(im: Image.Image, bboxes: dict) -> None:
    arr = np.array(im)
    for name in ("h1", "h2", "cn", "hours_en", "hours_zh", "metro"):
        x0, y0, x1, y1 = bboxes[name]
        pad = 6
        xa, ya = max(0, x0 - pad), max(0, y0 - pad)
        xb, yb = min(W, x1 + pad), min(H, y1 + pad)
        block = arr[ya:yb, xa:xb]
        lum = 0.2126 * block[:, :, 0] + 0.7152 * block[:, :, 1] + 0.0722 * block[:, :, 2]
        typ = lum[lum < 55]
        bg = lum[lum > 80]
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

    def save_box(name, box, pad=16):
        x0, y0, x1, y1 = box
        crop = im.crop((max(0, x0 - pad), max(0, y0 - pad), min(W, x1 + pad), min(H, y1 + pad)))
        p1 = QC / f"{name}-1x.png"
        p2 = QC / f"{name}-2x.png"
        crop.save(p1)
        crop.resize((crop.width * 2, crop.height * 2), Image.Resampling.NEAREST).save(p2)
        print(f"CJK crop {name}: ink={box} -> {p1.name}")

    save_box("cjk-invite", bboxes["cn"], pad=16)
    save_box("cjk-hours-zh", bboxes["hours_zh"], pad=12)
    save_box("cjk-metro", bboxes["metro"], pad=12)
    # tighter glyph crops (smaller pad) as requested
    save_box("cjk-invite-tight", bboxes["cn"], pad=6)
    save_box("cjk-hours-zh-tight", bboxes["hours_zh"], pad=4)
    save_box("cjk-metro-tight", bboxes["metro"], pad=4)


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
    labels = [lab for lab, _ in LAST6] + [PHOTO_COMPARE[0], "12-05 D v2"]
    paths = [p for _, p in LAST6] + [PHOTO_COMPARE[1], str(final)]
    tw, th = 216, 384
    pad, cap = 14, 36
    cols = 8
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


def build_photo() -> Image.Image:
    src = Image.open(SRC).convert("RGB")
    if src.size != (6000, 4000):
        raise SystemExit(f"Unexpected source size {src.size}, expected 6000×4000")
    crop = src.crop(CROP)
    if crop.size != (1872, 3328):
        raise SystemExit(f"Unexpected crop size {crop.size}")
    im = crop.resize((W, H), Image.Resampling.LANCZOS)
    im = grade(im, **GRADE_KW)
    im = im.filter(ImageFilter.UnsharpMask(radius=1.1, percent=70, threshold=2))
    return im


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    WORK.mkdir(parents=True, exist_ok=True)
    QC.mkdir(parents=True, exist_ok=True)

    print("CJK cmap checks:")
    assert_cmap(NOTO_SERIF, TEXT_CN, NOTO_SC_INDEX, "Noto Serif CJK SC Regular / invitation")
    assert_cmap(NOTO_SANS, TEXT_HOURS_ZH + TEXT_METRO, NOTO_SC_INDEX, "Noto Sans CJK SC Regular / hours+metro")
    # Also confirm Latin faces can draw the English (no cmap assert needed;
    # Instrument Serif and Space Grotesk cover this ASCII + en dash).
    for path, label, sample in (
        (SERIF_ROMAN, "Instrument Serif Regular", TEXT_H1),
        (SERIF_ITALIC, "Instrument Serif Italic", TEXT_H2),
        (SPACE_VAR, "Space Grotesk var", TEXT_HOURS_EN),
    ):
        cmap = TTFont(str(path)).getBestCmap()
        missing = [ch for ch in sample if (not ch.isspace()) and ord(ch) not in cmap]
        if missing:
            raise SystemExit(f"Latin cmap FAIL {label}: {missing}")
        print(f"  cmap OK  {label}: {sample}")

    fonts = load_fonts()
    pos = layout_pos(fonts)

    photo = build_photo()
    photo.save(WORK / "graded-no-type.jpg", "JPEG", quality=94, subsampling=0, optimize=True)
    print("wrote", WORK / "graded-no-type.jpg")

    im, bboxes = compose(photo, fonts, pos)
    bbox_ok(bboxes)
    contrast_report(im, bboxes)

    dest = OUT / FINAL_NAME
    im.save(dest, "JPEG", quality=94, subsampling=0, optimize=True)
    print("wrote", dest, im.size, dest.stat().st_size, "bytes")

    # QC frames
    im.save(QC / "full-1080x1920.jpg", "JPEG", quality=94, subsampling=0, optimize=True)
    im.resize((216, 384), Image.Resampling.LANCZOS).save(QC / "thumb-216x384.jpg", quality=90)
    im.resize((216, 270), Image.Resampling.LANCZOS).save(QC / "thumb-216x270.jpg", quality=90)
    photo.save(QC / "graded-no-type.jpg", "JPEG", quality=94, subsampling=0, optimize=True)

    cjk_crops(im, bboxes)
    safe_zone_guide(im, bboxes["all"], QC / "safe-zone-guide.jpg")
    contact_sheet(dest)

    print("DONE")
    print("CROP", CROP)
    print("POS", {k: pos[k] for k in pos})
    print("BBOXES", bboxes)


if __name__ == "__main__":
    main()
