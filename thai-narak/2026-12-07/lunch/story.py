#!/usr/bin/env python3
"""Thai Narak Story — 2026-12-07 lunch — Sunlit Limestone Plate.

Monday lunch Story. Dish of the day: Thai Durian Spring Rolls / 泰式榴莲春卷.
Medium: typography-free photoreal generated visual (not an authentic
restaurant photograph), with a left-aligned editorial lockup in warm
dark teak ink on a naturally light limestone upper field.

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
# Plate rim sits near y=713 after the exact 9:16 crop; keep type clear of it.
PLATE_CLEAR_Y = 680

OUT = Path("/workspace/thai-narak-out/2026-12-07/lunch")
WORK = OUT / "work"
QC = OUT / "qc"

SRC = WORK / "plate-gen-v1.png"
# Source is 1536×2736 (near 9:16). Exact 9:16 window: 1530×2720.
CROP = (3, 0, 1533, 2720)
assert (CROP[2] - CROP[0], CROP[3] - CROP[1]) == (1530, 2720)
assert 1530 * 16 == 2720 * 9

FONT_DIR = Path("/workspace/thai-narak-out/fonts")
PLAYFAIR_VAR = FONT_DIR / "playfairdisplay/PlayfairDisplay[wght].ttf"
PLAYFAIR_IT_VAR = FONT_DIR / "playfairdisplay/PlayfairDisplay-Italic[wght].ttf"
NUNITO_VAR = FONT_DIR / "nunito/Nunito[wght].ttf"
NOTO_SERIF_R = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Regular.ttc"
NOTO_SERIF_B = "/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc"
NOTO_SANS_R = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
NOTO_SC_INDEX = 2  # Simplified Chinese

# Warm dark teak / charcoal on pale limestone. No gold, no cream-on-light.
INK = (42, 31, 24)          # #2A1F18 deep teak
INK_SOFT = (52, 38, 30)     # #34261E quieter than headline, still dark teak

TEXT_H1 = "Durian,"
TEXT_H2 = "spring rolls."
TEXT_EYE = "今日推荐"
TEXT_DISH = "泰式榴莲春卷"
TEXT_HOURS_EN = "LUNCH 11:00–15:00"
TEXT_HOURS_ZH = "午市"
TEXT_METRO = "地铁1号线 西门口站"

FINAL_NAME = "story-2026-12-07-lunch-v1.jpg"

# Last 6 published, newest first.
LAST6 = [
    ("12-06 D cyanotype", "/workspace/thai-narak-out/2026-12-06/dinner/story-2026-12-06-dinner-v1.jpg"),
    ("12-06 L woodcut", "/workspace/thai-narak-out/2026-12-06/lunch/story-2026-12-06-lunch-v1.jpg"),
    ("12-05 D photo", "/workspace/thai-narak-out/2026-12-05/dinner/story-2026-12-05-dinner-v2.jpg"),
    ("12-05 L film", "/workspace/thai-narak-out/2026-12-05/lunch/story-2026-12-05-lunch-v1.jpg"),
    ("12-03 L photoreal", "/workspace/thai-narak-out/2026-12-03/lunch/story-2026-12-03-lunch-v2.jpg"),
    ("12-02 D graphic", "/workspace/thai-narak-out/2026-12-02/dinner/story-2026-12-02-dinner-v2.jpg"),
]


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


def tracked_width(draw: ImageDraw.ImageDraw, text: str, fnt, sp: float = 0) -> float:
    if not text:
        return 0.0
    return sum(draw.textlength(ch, font=fnt) for ch in text) + sp * (len(text) - 1)


def measure_ink(size, painter) -> tuple[int, int, int, int]:
    mask = Image.new("L", size, 0)
    painter(ImageDraw.Draw(mask), 255)
    box = mask.getbbox()
    if box is None:
        raise SystemExit("measure_ink: nothing painted")
    return box


def load_fonts() -> dict:
    roman = instance_var(PLAYFAIR_VAR, WORK / "PlayfairDisplay-600.ttf", wght=600)
    italic = instance_var(PLAYFAIR_IT_VAR, WORK / "PlayfairDisplay-Italic-500.ttf", wght=500)
    nunito = instance_var(NUNITO_VAR, WORK / "Nunito-600.ttf", wght=600)
    return {
        "h1": font(roman, 108),
        "h2": font(italic, 86),
        "eye": font(NOTO_SERIF_R, 30, index=NOTO_SC_INDEX),
        "dish": font(NOTO_SERIF_B, 36, index=NOTO_SC_INDEX),
        "hours_en": font(nunito, 24),
        "hours_zh": font(NOTO_SANS_R, 24, index=NOTO_SC_INDEX),
        "metro": font(NOTO_SANS_R, 24, index=NOTO_SC_INDEX),
        "_roman_path": roman,
        "_italic_path": italic,
        "_nunito_path": nunito,
    }


def layout_pos(fonts: dict) -> dict:
    """Left-aligned editorial lockup in the open light upper limestone field.

    Three groups: headline / 今日推荐+dish / hours+metro.
    Packed by ink, not em-box. All ink stays inside y=250–PLATE_CLEAR_Y.
    """
    x = 92
    eye_sp = 6.0
    hours_en_sp = 1.2
    tmp = ImageDraw.Draw(Image.new("RGB", (W, H)))

    h2_bearing = tmp.textbbox((0, 0), TEXT_H2, font=fonts["h2"])[0]
    x_h2 = x - h2_bearing

    w_en_tr = tracked_width(tmp, TEXT_HOURS_EN, fonts["hours_en"], hours_en_sp)
    gap_zh = 16
    x_hours_zh = x + w_en_tr + gap_zh

    def ink_at(y, painter):
        return measure_ink((W, H), lambda d, f: painter(d, f, y))

    h1_bear = ink_at(0, lambda d, f, y: d.text((x, y), TEXT_H1, font=fonts["h1"], fill=f))[1]
    h2_bear = ink_at(0, lambda d, f, y: d.text((x_h2, y), TEXT_H2, font=fonts["h2"], fill=f))[1]
    eye_bear = ink_at(
        0,
        lambda d, f, y: draw_tracked(d, (x, y), TEXT_EYE, fonts["eye"], f, sp=eye_sp),
    )[1]
    dish_bear = ink_at(0, lambda d, f, y: d.text((x, y), TEXT_DISH, font=fonts["dish"], fill=f))[1]
    hours_en_bear = ink_at(
        0,
        lambda d, f, y: draw_tracked(
            d, (x, y), TEXT_HOURS_EN, fonts["hours_en"], f, sp=hours_en_sp
        ),
    )[1]
    metro_bear = ink_at(0, lambda d, f, y: d.text((x, y), TEXT_METRO, font=fonts["metro"], fill=f))[1]

    # Start just under the safe top. Pack tightly but with group breaths.
    y_h1_ink = 268
    y_h1 = y_h1_ink - h1_bear
    h1_ink = ink_at(y_h1, lambda d, f, y: d.text((x, y), TEXT_H1, font=fonts["h1"], fill=f))

    y_h2_ink = h1_ink[3] + 4
    y_h2 = y_h2_ink - h2_bear
    h2_ink = ink_at(y_h2, lambda d, f, y: d.text((x_h2, y), TEXT_H2, font=fonts["h2"], fill=f))

    y_eye_ink = h2_ink[3] + 36
    y_eye = y_eye_ink - eye_bear
    eye_ink = ink_at(
        y_eye,
        lambda d, f, y: draw_tracked(d, (x, y), TEXT_EYE, fonts["eye"], f, sp=eye_sp),
    )

    y_dish_ink = eye_ink[3] + 12
    y_dish = y_dish_ink - dish_bear
    dish_ink = ink_at(y_dish, lambda d, f, y: d.text((x, y), TEXT_DISH, font=fonts["dish"], fill=f))

    y_hours_ink = dish_ink[3] + 28
    y_hours = y_hours_ink - hours_en_bear

    # Optical nudge: CJK 午市 vs Nunito on the same y.
    hours_zh_dy = 1

    # Metro sits on the next line of the same group; measure after hours ink.
    hours_en_ink = ink_at(
        y_hours,
        lambda d, f, y: draw_tracked(
            d, (x, y), TEXT_HOURS_EN, fonts["hours_en"], f, sp=hours_en_sp
        ),
    )
    hours_zh_ink = ink_at(
        0,
        lambda d, f, y: d.text((x_hours_zh, y), TEXT_HOURS_ZH, font=fonts["hours_zh"], fill=f),
    )
    y_metro_ink = max(hours_en_ink[3], hours_en_ink[1] + (hours_zh_ink[3] - hours_zh_ink[1]) + hours_zh_dy) + 10
    y_metro = y_metro_ink - metro_bear

    return dict(
        x=x,
        x_h2=x_h2,
        x_hours_zh=x_hours_zh,
        eye_sp=eye_sp,
        hours_en_sp=hours_en_sp,
        hours_zh_dy=hours_zh_dy,
        y_h1=y_h1,
        y_h2=y_h2,
        y_eye=y_eye,
        y_dish=y_dish,
        y_hours=y_hours,
        y_metro=y_metro,
        w_en_tr=w_en_tr,
    )


def paint_lines(draw: ImageDraw.ImageDraw, fonts: dict, pos: dict, fill, fill_hours=None) -> None:
    if fill_hours is None:
        fill_hours = fill
    x = pos["x"]
    draw.text((x, pos["y_h1"]), TEXT_H1, font=fonts["h1"], fill=fill)
    draw.text((pos["x_h2"], pos["y_h2"]), TEXT_H2, font=fonts["h2"], fill=fill)
    draw_tracked(draw, (x, pos["y_eye"]), TEXT_EYE, fonts["eye"], fill, sp=pos["eye_sp"])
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
    draw.text((x, pos["y_metro"]), TEXT_METRO, font=fonts["metro"], fill=fill_hours)


def build_plate() -> Image.Image:
    src = Image.open(SRC).convert("RGB")
    if src.size != (1536, 2736):
        raise SystemExit(f"Unexpected source size {src.size}, expected 1536×2736")
    crop = src.crop(CROP)
    if crop.size != (1530, 2720):
        raise SystemExit(f"Unexpected crop size {crop.size}")
    im = crop.resize((W, H), Image.Resampling.LANCZOS)
    # Mild sharpen only — this is a downscale from 2K, not an upscale.
    im = im.filter(ImageFilter.UnsharpMask(radius=0.9, percent=32, threshold=2))
    return im


def compose(base: Image.Image, fonts: dict, pos: dict) -> tuple[Image.Image, dict]:
    # Clean ink on naturally light limestone. No box, no darkened band, no
    # heavy drop shadow. A 1px warm impression keeps thin serifs from
    # thinning out on the stone grain.
    mask = Image.new("L", (W, H), 0)
    paint_lines(ImageDraw.Draw(mask), fonts, pos, 255)
    sh = mask.filter(ImageFilter.GaussianBlur(0.8))
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sm = Image.new("L", (W, H), 0)
    sm.paste(sh, (0, 1))
    layer.paste((*INK, 40), (0, 0), sm)
    out = Image.alpha_composite(base.convert("RGBA"), layer)
    paint_lines(ImageDraw.Draw(out), fonts, pos, INK, fill_hours=INK_SOFT)
    out = out.convert("RGB")

    def one(painter):
        return measure_ink((W, H), painter)

    bboxes = {
        "h1": one(lambda d, f: d.text((pos["x"], pos["y_h1"]), TEXT_H1, font=fonts["h1"], fill=f)),
        "h2": one(lambda d, f: d.text((pos["x_h2"], pos["y_h2"]), TEXT_H2, font=fonts["h2"], fill=f)),
        "eye": one(
            lambda d, f: draw_tracked(
                d, (pos["x"], pos["y_eye"]), TEXT_EYE, fonts["eye"], f, sp=pos["eye_sp"]
            )
        ),
        "dish": one(lambda d, f: d.text((pos["x"], pos["y_dish"]), TEXT_DISH, font=fonts["dish"], fill=f)),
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
        "metro": one(
            lambda d, f: d.text((pos["x"], pos["y_metro"]), TEXT_METRO, font=fonts["metro"], fill=f)
        ),
        "all": one(lambda d, f: paint_lines(d, fonts, pos, f)),
    }
    return out, bboxes


def bbox_ok(bboxes: dict) -> None:
    x0, y0, x1, y1 = bboxes["all"]
    print(f"text ink bbox: {bboxes['all']}  (w={x1 - x0} h={y1 - y0})")
    for k, b in bboxes.items():
        print(f"  {k:10s} {b}  y={b[1]}–{b[3]}")
    if y0 < SAFE_TOP:
        raise SystemExit(f"SAFE ZONE FAIL: text starts at y={y0} < {SAFE_TOP}")
    if y1 > SAFE_ALL_BOTTOM:
        raise SystemExit(f"SAFE ZONE FAIL: text ends at y={y1} > {SAFE_ALL_BOTTOM}")
    main_bottom = max(bboxes[k][3] for k in ("h1", "h2", "eye", "dish"))
    if main_bottom > SAFE_MAIN_BOTTOM:
        raise SystemExit(
            f"SAFE ZONE FAIL: main type must end at y≤{SAFE_MAIN_BOTTOM}, got {main_bottom}"
        )
    if y1 > PLATE_CLEAR_Y:
        raise SystemExit(
            f"LAYOUT FAIL: type ends at y={y1}, too close to / over the plate rim (clear y={PLATE_CLEAR_Y})"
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

    # Dark type on light limestone.
    for name in ("h1", "h2", "eye", "dish", "hours_en", "hours_zh", "metro"):
        x0, y0, x1, y1 = bboxes[name]
        pad = 8
        xa, ya = max(0, x0 - pad), max(0, y0 - pad)
        xb, yb = min(W, x1 + pad), min(H, y1 + pad)
        block = arr[ya:yb, xa:xb]
        lum = 0.2126 * block[:, :, 0] + 0.7152 * block[:, :, 1] + 0.0722 * block[:, :, 2]
        typ = lum[lum < 90]
        bg = lum[lum > 150]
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
            crop.resize((crop.width * 2, crop.height * 2), Image.Resampling.NEAREST).save(
                QC / f"{name}-2x.png"
            )
        print(f"crop {name}: ink={box} pad={pad} -> {p1.name}")

    save_box("cjk-tuijian", bboxes["eye"], pad=8)
    save_box("cjk-tuijian-tight", bboxes["eye"], pad=4)
    save_box("cjk-dish", bboxes["dish"], pad=8)
    save_box("cjk-dish-tight", bboxes["dish"], pad=4)
    save_box("cjk-wushi", bboxes["hours_zh"], pad=6)
    save_box("cjk-wushi-tight", bboxes["hours_zh"], pad=3)
    save_box("cjk-metro", bboxes["metro"], pad=8)
    save_box("cjk-metro-tight", bboxes["metro"], pad=4)

    h1h2 = (
        min(bboxes["h1"][0], bboxes["h2"][0]),
        min(bboxes["h1"][1], bboxes["h2"][1]),
        max(bboxes["h1"][2], bboxes["h2"][2]),
        max(bboxes["h1"][3], bboxes["h2"][3]),
    )
    save_box("en-headline", h1h2, pad=12)
    save_box("en-h1", bboxes["h1"], pad=8)
    save_box("en-h2", bboxes["h2"], pad=8)

    group2 = (
        min(bboxes["eye"][0], bboxes["dish"][0]),
        min(bboxes["eye"][1], bboxes["dish"][1]),
        max(bboxes["eye"][2], bboxes["dish"][2]),
        max(bboxes["eye"][3], bboxes["dish"][3]),
    )
    save_box("group-dish", group2, pad=10)

    hours = (
        min(bboxes["hours_en"][0], bboxes["hours_zh"][0], bboxes["metro"][0]),
        min(bboxes["hours_en"][1], bboxes["hours_zh"][1], bboxes["metro"][1]),
        max(bboxes["hours_en"][2], bboxes["hours_zh"][2], bboxes["metro"][2]),
        max(bboxes["hours_en"][3], bboxes["hours_zh"][3], bboxes["metro"][3]),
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
    od.rectangle((0, PLATE_CLEAR_Y, W, PLATE_CLEAR_Y + 3), fill=(40, 120, 220, 140))
    g = Image.alpha_composite(final.convert("RGBA"), ov).convert("RGB")
    d = ImageDraw.Draw(g)
    d.line((0, SAFE_TOP, W, SAFE_TOP), fill=(255, 80, 80), width=2)
    d.line((0, SAFE_MAIN_BOTTOM, W, SAFE_MAIN_BOTTOM), fill=(255, 200, 80), width=2)
    d.line((0, SAFE_ALL_BOTTOM, W, SAFE_ALL_BOTTOM), fill=(255, 80, 80), width=2)
    d.line((0, PLATE_CLEAR_Y, W, PLATE_CLEAR_Y), fill=(80, 160, 255), width=2)
    x0, y0, x1, y1 = ink
    d.rectangle((x0, y0, x1, y1), outline=(80, 220, 140), width=2)
    try:
        fnt = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 20)
    except Exception:
        fnt = ImageFont.load_default()
    d.text((16, SAFE_TOP + 8), f"safe top y={SAFE_TOP}", font=fnt, fill=(255, 200, 200))
    d.text((16, PLATE_CLEAR_Y + 8), f"plate-clear y={PLATE_CLEAR_Y}", font=fnt, fill=(180, 210, 255))
    d.text((16, SAFE_MAIN_BOTTOM - 24), f"main bottom y={SAFE_MAIN_BOTTOM}", font=fnt, fill=(255, 230, 150))
    d.text((16, SAFE_ALL_BOTTOM + 8), f"all-text bottom y={SAFE_ALL_BOTTOM}", font=fnt, fill=(255, 200, 200))
    d.text((16, max(8, y0 - 22)), f"ink {ink}", font=fnt, fill=(40, 80, 40))
    g.save(dest, quality=90)
    print("safe-zone guide:", dest)


def contact_sheet(final: Path) -> Path:
    labels = ["12-07 L DRAFT"] + [lab for lab, _ in LAST6]
    paths = [str(final)] + [p for _, p in LAST6]
    for p in paths:
        if not Path(p).is_file():
            raise SystemExit(f"contact sheet missing: {p}")
    tw, th = 216, 384
    pad, cap = 14, 40
    cols = 7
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


def sharpness_report(plate: Image.Image) -> None:
    def blurdiff(im: Image.Image, box=None) -> float:
        crop = im if box is None else im.crop(box)
        a = np.asarray(crop.convert("L"), dtype=np.float32)
        b = np.asarray(crop.convert("L").filter(ImageFilter.GaussianBlur(1.2)), dtype=np.float32)
        return float(np.abs(a - b).mean())

    print(f"sharpness blur-diff full plate: {blurdiff(plate):.3f}")
    print(f"  upper 0-700:     {blurdiff(plate, (0, 0, W, 700)):.3f}")
    print(f"  food 700-1600:   {blurdiff(plate, (80, 700, W - 80, 1600)):.3f}")
    print(f"  lower 1600-1920: {blurdiff(plate, (0, 1600, W, H)):.3f}")


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    WORK.mkdir(parents=True, exist_ok=True)
    QC.mkdir(parents=True, exist_ok=True)

    print("CJK / Latin cmap checks:")
    fonts = load_fonts()
    assert_cmap(fonts["_roman_path"], TEXT_H1, label="Playfair Display roman wght=600")
    assert_cmap(fonts["_italic_path"], TEXT_H2, label="Playfair Display italic wght=500")
    assert_cmap(NOTO_SERIF_R, TEXT_EYE, NOTO_SC_INDEX, "Noto Serif CJK SC Regular / 今日推荐")
    assert_cmap(NOTO_SERIF_B, TEXT_DISH, NOTO_SC_INDEX, "Noto Serif CJK SC Bold / 泰式榴莲春卷")
    assert_cmap(fonts["_nunito_path"], TEXT_HOURS_EN, label="Nunito SemiBold 600")
    assert_cmap(NOTO_SANS_R, TEXT_HOURS_ZH, NOTO_SC_INDEX, "Noto Sans CJK SC Regular / 午市")
    assert_cmap(NOTO_SANS_R, TEXT_METRO, NOTO_SC_INDEX, "Noto Sans CJK SC Regular / 地铁1号线 西门口站")

    pos = layout_pos(fonts)
    print("POS", {k: (round(v, 2) if isinstance(v, float) else v) for k, v in pos.items()})

    plate = build_plate()
    plate.save(WORK / "plate-1080x1920.jpg", "JPEG", quality=94, subsampling=0, optimize=True)
    print("wrote", WORK / "plate-1080x1920.jpg")
    sharpness_report(plate)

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
