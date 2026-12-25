"""LinkWin @linkwinco_fa Persian Reel, 25 Dec 2026 — «۶ هفته تا سال نو چینی ۲۰۲۷»

ART DIRECTION: "Crimson Lantern & Warm Obsidian"
  Full-bleed live-action Mixkit port/factory/warehouse/shipping footage
  (36337, 14631, 23406, 39462, 45848, 11937 — Mixkit Stock Video Free License)
  graded deep warm obsidian-espresso (#181210) with warm lantern-gold highlights (#D9A75A).
  Overlays: sharp architectural dark-lacquer cards (#231917 at 86% alpha, 1.5px antique-gold border,
  top crimson rule #AC3E33, jade-celadon #4FA88B step indices) + thin gold progress rail.
  Completely distinct from 24 Dec "Release Folio" (cool midnight-slate rounded cards).
Type: Vazirmatn (Black / ExtraBold / Bold / SemiBold / Medium), zero letter-spacing, full RTL shaping.
Safe zones (Ali 13 Dec 2026): overlays x 100..880, subtitles x 100..860, y inside 4:5 band 276..1580.
Logo: official linkwin_mark signature, all-white #F6F3EC, 66% opacity, drop shadow only, lower-left 88/1478, seal 50.
"""
import os, subprocess, sys, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = "/workspace/Linkwin-social"
OUT = os.path.join(ROOT, "posts", "2026-12-25", "fa", "reel")
A = os.path.join(OUT, "assets")
FOOT = "/workspace/lw-1225/reelwork"
W, H, FPS = 1080, 1920, 30
DUR = 57.60
NF = int(round(DUR * FPS))

# Palette — Crimson Lantern & Warm Obsidian
OBSIDIAN  = (24, 18, 16)       # #181210
LACQUER   = (35, 25, 23)       # #231917
GOLD      = (217, 167, 90)     # #D9A75A
CRIMSON   = (172, 62, 51)      # #AC3E33 (editorial accent only; never on logo)
JADE      = (79, 168, 139)     # #4FA88B
PARCHMENT = (250, 243, 230)    # #FAF3E6
SAND      = (214, 199, 178)    # #D6C7B2

VF = "/home/box/.local/share/fonts/vazirmatn/"
TEXT_LEFT = 100
TEXT_RIGHT = 880
CARD_W = TEXT_RIGHT - TEXT_LEFT  # 780
SUB_RIGHT = 860
SUB_BOTTOM = 1395

def F(name, sz):
    return ImageFont.truetype(VF + f"Vazirmatn-{name}.ttf", sz)

def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))

def seg(t, a, b):
    return clamp((t - a) / (b - a)) if b > a else float(t >= a)

def eo_expo(x):
    return 1 - 2 ** (-10 * x) if x < 1 else 1.0

def eo_cubic(x):
    return 1 - (1 - x) ** 3

_tc = {}
def text_img(text, font, fill, alpha=255, rtl=True):
    key = (text, id(font), fill, alpha, rtl)
    if key in _tc:
        return _tc[key]
    asc, desc = font.getmetrics()
    kw = dict(direction="rtl", language="fa") if rtl else {}
    w = int(math.ceil(font.getlength(text, **kw))) + 28
    im = Image.new("RGBA", (w, asc + desc + 28), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((14, 14), text, font=font, fill=fill + (alpha,), **kw)
    arr = np.asarray(im).astype(np.float32) / 255.0
    _tc[key] = arr
    return arr

def text_width(text, font, rtl=True):
    return font.getlength(text, direction="rtl", language="fa") if rtl else font.getlength(text)

def put(frame, lay, x, y, op=1.0):
    if op <= 0:
        return
    h, w = lay.shape[:2]
    ix, iy = int(math.floor(x)), int(math.floor(y))
    fx, fy = x - ix, y - iy
    if fx > 1e-3 or fy > 1e-3:
        M = np.float32([[1, 0, fx], [0, 1, fy]])
        pad = np.zeros((h + 2, w + 2, 4), np.float32)
        pad[:h, :w] = lay
        lay = cv2.warpAffine(pad, M, (w + 2, h + 2), flags=cv2.INTER_LINEAR)
        h, w = lay.shape[:2]
    x0, y0 = max(ix, 0), max(iy, 0)
    x1, y1 = min(ix + w, W), min(iy + h, H)
    if x1 <= x0 or y1 <= y0:
        return
    sub = lay[y0 - iy:y1 - iy, x0 - ix:x1 - ix]
    a = sub[..., 3:4] * op
    frame[y0:y1, x0:x1] = frame[y0:y1, x0:x1] * (1 - a) + sub[..., :3] * a

def put_text_right(frame, text, font, fill, x_right, y, op=1.0, shadow=0.55, rtl=True):
    if op <= 0:
        return
    arr = text_img(text, font, fill, 255, rtl=rtl)
    w = arr.shape[1]
    x = x_right - w + 14
    if shadow > 0:
        sh = arr.copy()
        sh[..., :3] = 0.0
        put(frame, sh, x, y + 3, op * shadow)
    put(frame, arr, x, y, op)

def put_text_center(frame, text, font, fill, cx, y, op=1.0, shadow=0.55, rtl=True):
    if op <= 0:
        return
    arr = text_img(text, font, fill, 255, rtl=rtl)
    w = arr.shape[1]
    x = cx - w / 2.0
    if shadow > 0:
        sh = arr.copy()
        sh[..., :3] = 0.0
        put(frame, sh, x, y + 3, op * shadow)
    put(frame, arr, x, y, op)

_rc = {}
def rrect(w, h, r, fill, alpha=1.0, border=None, bw=0):
    key = (w, h, r, fill, round(alpha, 3), border, bw)
    if key in _rc:
        return _rc[key]
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle(
        [bw, bw, w - 1 - bw, h - 1 - bw], radius=r,
        fill=fill + (int(round(alpha * 255)),),
        outline=(border + (225,)) if border else None, width=bw
    )
    arr = np.asarray(im).astype(np.float32) / 255.0
    _rc[key] = arr
    return arr

def card_shadow(frame, x, y, w, h, op=1.0):
    put(frame, rrect(int(w) + 12, int(h) + 12, 12, (0, 0, 0), 0.34), x - 6, y + 8, op)

def draw_lacquer_card(frame, x, y, w, h, op, top_accent=GOLD, slide_y=0.0):
    if op <= 0:
        return
    yy = y + slide_y
    card_shadow(frame, x, yy, w, h, op)
    put(frame, rrect(int(w), int(h), 8, LACQUER, 0.88, border=GOLD, bw=2), x, yy, op)
    if top_accent is not None:
        put(frame, rrect(int(w) - 4, 6, 2, top_accent, 0.98), x + 2, yy + 2, op)

def draw_chapter_tag(frame, label, op):
    if op <= 0:
        return
    ft = F("Bold", 26)
    tw = int(math.ceil(text_width(label, ft, rtl=True)))
    pw = tw + 44
    ph = 54
    px = TEXT_RIGHT - pw
    py = 296
    put(frame, rrect(pw, ph, 6, CRIMSON, 0.94, border=GOLD, bw=1), px, py, op)
    put_text_center(frame, label, ft, PARCHMENT, px + pw / 2.0, py - 4, op, shadow=0.25, rtl=True)

def draw_progress_rail(frame, t):
    # Thin gold countdown rail at y=274 across x=100..880
    put(frame, rrect(CARD_W, 4, 2, SAND, 0.25), TEXT_LEFT, 274, 0.9)
    prog = clamp(t / DUR)
    pw = max(6, int(round(CARD_W * prog)))
    # Fill right-to-left for Persian RTL feel
    put(frame, rrect(pw, 4, 2, GOLD, 0.95), TEXT_RIGHT - pw, 274, 0.95)

# ---------------- footage ----------------
class Clip:
    def __init__(self, name, dur, cx0=0.5, cx1=0.5, z0=1.0, z1=1.06, off=0.0, speed=1.0):
        self.name, self.dur = name, dur
        self.cx0, self.cx1, self.z0, self.z1 = cx0, cx1, z0, z1
        self.off, self.speed = off, speed
        self.cap = None
        self.pos = -1
        self.cur = None

    def load(self):
        if self.cap is not None:
            return
        self.cap = cv2.VideoCapture(os.path.join(FOOT, self.name))
        self.sw = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        self.sh = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        self.n = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
        self.sfps = self.cap.get(cv2.CAP_PROP_FPS) or 25.0
        self.pos = -1
        self.cur = None

    def free(self):
        if self.cap is not None:
            self.cap.release()
            self.cap = None
        self.cur = None
        self.pos = -1

    def read(self, i):
        if i < self.pos:
            self.cap.release()
            self.cap = cv2.VideoCapture(os.path.join(FOOT, self.name))
            self.pos = -1
        while self.pos < i:
            ok, fr = self.cap.read()
            if not ok:
                break
            self.cur = cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)
            self.pos += 1
        return self.cur

    def frame(self, t):
        self.load()
        src_t = self.off + t * self.speed
        max_t = max(0.1, (self.n - 2) / self.sfps)
        src_t = clamp(src_t, 0.0, max_t)
        i = int(clamp(round(src_t * self.sfps), 0, max(0, self.n - 1)))
        p = clamp(t / max(self.dur, 0.1))
        z = self.z0 + (self.z1 - self.z0) * p
        cx = self.cx0 + (self.cx1 - self.cx0) * p
        scale_base = max(W / self.sw, H / self.sh)
        s = scale_base * z
        cw, ch = W / s, H / s
        x0 = clamp(cx * self.sw - cw / 2, 0, max(0, self.sw - cw))
        y0 = max(0, (self.sh - ch) / 2)
        M = np.float32([[s, 0, -x0 * s], [0, s, -y0 * s]])
        out = cv2.warpAffine(self.read(i), M, (W, H), flags=cv2.INTER_LINEAR)
        return out.astype(np.float32) / 255.0

YYN = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
def grade(f, dark=0.16):
    g = f.copy()
    lum = g @ np.array([0.299, 0.587, 0.114], np.float32)
    # Warm obsidian-espresso shadows, burnished amber highlights
    g[..., 0] = g[..., 0] * 1.05
    g[..., 1] = g[..., 1] * 0.99
    g[..., 2] = g[..., 2] * 0.90
    g = lum[..., None] * 0.20 + g * 0.80
    sh = np.clip(1 - lum, 0, 1)[..., None]
    g = g * (1 - 0.36 * sh) + (np.array(OBSIDIAN, np.float32) / 255.0) * 0.36 * sh
    g = (g - 0.5) * 1.10 + 0.5
    top = np.clip((0.36 - YYN) / 0.36, 0, 1) ** 1.35 * 0.46
    bot = np.clip((YYN - 0.46) / 0.54, 0, 1) ** 1.25 * 0.70
    g = g * (1 - top - bot)
    if dark:
        g = g * (1 - dark)
    return np.clip(g, 0, 1)

# 6 scenes locked to Gemini Orus VO sentence pauses
CUTS = [6.85, 15.05, 26.90, 36.20, 50.10]
SC = [
    (0.00,  6.85, Clip("clip_36337.mp4",  6.85, 0.46, 0.54, 1.00, 1.06, off=0.2, speed=1.00)),
    (6.85, 15.05, Clip("clip_14631.mp4",  8.20, 0.50, 0.46, 1.02, 1.07, off=2.0, speed=1.00)),
    (15.05, 26.90, Clip("clip_23406.mp4", 11.85, 0.52, 0.46, 1.00, 1.06, off=0.0, speed=0.90)),
    (26.90, 36.20, Clip("clip_39462.mp4",  9.30, 0.48, 0.54, 1.00, 1.06, off=0.0, speed=0.84)),
    (36.20, 50.10, Clip("clip_45848.mp4", 13.90, 0.48, 0.54, 1.00, 1.06, off=1.0, speed=1.00)),
    (50.10, DUR,  Clip("clip_11937.mp4",  7.50, 0.48, 0.53, 1.00, 1.05, off=4.0, speed=1.00)),
]

def scene_of(t):
    for k, (s, e, _) in enumerate(SC):
        if s <= t < e:
            return k
    return len(SC) - 1

def scene_overlay(f, k, t):
    s, e, _ = SC[k]
    lt = t - s
    fade_out = 1.0 - eo_cubic(seg(t, e - 0.30, e)) if k < len(SC) - 1 else 1.0

    if k == 0:
        # Scene 0: Hook — 6 Weeks to CNY 2027
        op = eo_cubic(seg(lt, 0.10, 0.55)) * fade_out
        draw_chapter_tag(f, "شمارش معکوس ۲۰۲۷", op)

        # Architectural dark lacquer hero frame
        p1 = eo_expo(seg(lt, 0.20, 0.85))
        draw_lacquer_card(f, TEXT_LEFT, 415, CARD_W, 430, op * p1, top_accent=CRIMSON, slide_y=(1 - p1) * 28)
        if op * p1 > 0.02:
            put_text_right(f, "فقط ۶ هفته", F("Black", 94), GOLD, TEXT_RIGHT - 36, 442, op * p1, shadow=0.5)
            put_text_right(f, "تا سال نو چینی ۲۰۲۷", F("ExtraBold", 54), PARCHMENT, TEXT_RIGHT - 36, 578, op * p1, shadow=0.45)
            # Gold accent hairline
            put(f, rrect(CARD_W - 72, 3, 1, GOLD, 0.65), TEXT_LEFT + 36, 682, op * p1)
            p2 = eo_cubic(seg(lt, 2.8, 3.4))
            put_text_right(f, "برنامه‌ی خرید و حمل از چین را بسته‌اید؟", F("Bold", 34), SAND, TEXT_RIGHT - 36, 718, op * p2, shadow=0.35)

    elif k == 1:
        # Scene 1: Official State Council 2027 Calendar
        op = eo_cubic(seg(lt, 0.10, 0.50)) * fade_out
        draw_chapter_tag(f, "تقویم رسمی چین", op)

        p1 = eo_expo(seg(lt, 0.15, 0.75))
        draw_lacquer_card(f, TEXT_LEFT, 405, CARD_W, 480, op * p1, top_accent=GOLD, slide_y=(1 - p1) * 26)
        if op * p1 > 0.02:
            put_text_right(f, "اعلامیه‌ی رسمی شورای دولتی چین", F("SemiBold", 30), SAND, TEXT_RIGHT - 36, 432, op * p1, shadow=0.3)
            put_text_right(f, "۱۶ تا ۲۴ بهمن ۱۴۰۵", F("Black", 62), GOLD, TEXT_RIGHT - 36, 495, op * p1, shadow=0.45)
            put_text_right(f, "۵ تا ۱۳ فوریه ۲۰۲۷", F("ExtraBold", 42), PARCHMENT, TEXT_RIGHT - 36, 600, op * p1, shadow=0.4)
            put(f, rrect(CARD_W - 72, 2, 1, GOLD, 0.45), TEXT_LEFT + 36, 690, op * p1)

            # Bottom two crisp badges inside card
            p2 = eo_cubic(seg(lt, 1.8, 2.5))
            # Right badge: 9 days
            put(frame := f, rrect(340, 128, 6, OBSIDIAN, 0.85, border=CRIMSON, bw=2), TEXT_RIGHT - 36 - 340, 720, op * p2)
            put_text_right(f, "۹ روز تعطیل رسمی", F("ExtraBold", 30), PARCHMENT, TEXT_RIGHT - 56, 738, op * p2, shadow=0.2)
            put_text_right(f, "تعطیلات عید بهار", F("Medium", 24), SAND, TEXT_RIGHT - 56, 790, op * p2, shadow=0.2)

            # Left badge: Make-up Sundays
            put(f, rrect(340, 128, 6, OBSIDIAN, 0.85, border=GOLD, bw=1), TEXT_LEFT + 36, 720, op * p2)
            put_text_right(f, "روزهای کاری جبرانی", F("Bold", 26), GOLD, TEXT_LEFT + 36 + 320, 738, op * p2, shadow=0.2)
            put_text_right(f, "۱۱ و ۲۵ بهمن ۱۴۰۵", F("Medium", 24), PARCHMENT, TEXT_LEFT + 36 + 320, 790, op * p2, shadow=0.2)

    elif k == 2:
        # Scene 2: Real window closes much earlier (factories + warehouse/QC)
        op = eo_cubic(seg(lt, 0.10, 0.45)) * fade_out
        draw_chapter_tag(f, "پنجره‌ی واقعی واردات", op)

        p0 = eo_expo(seg(lt, 0.15, 0.65))
        put_text_right(f, "پنجره‌ی واقعی", F("Black", 58), PARCHMENT, TEXT_RIGHT, 378, op * p0, shadow=0.6)
        put_text_right(f, "خیلی زودتر بسته می‌شود", F("ExtraBold", 48), GOLD, TEXT_RIGHT, 466, op * p0, shadow=0.6)

        # Card 01 — Factories stop 1-2 weeks early (VO cue ~18.7s -> lt ~3.65s)
        p1 = eo_expo(seg(lt, 3.2, 3.9))
        if p1 > 0.01:
            draw_lacquer_card(f, TEXT_LEFT, 585, CARD_W, 185, op * p1, top_accent=CRIMSON, slide_y=(1 - p1) * 24)
            put(f, rrect(68, 68, 6, CRIMSON, 0.95), TEXT_RIGHT - 28 - 68, 618, op * p1)
            put_text_center(f, "۰۱", F("Black", 34), PARCHMENT, TEXT_RIGHT - 28 - 34, 614, op * p1, shadow=0.2)
            put_text_right(f, "توقف زودهنگام کارخانه‌ها", F("ExtraBold", 36), PARCHMENT, TEXT_RIGHT - 118, 612, op * p1, shadow=0.3)
            put_text_right(f, "۱ تا ۲ هفته پیش از تعطیلات رسمی", F("SemiBold", 28), SAND, TEXT_RIGHT - 118, 682, op * p1, shadow=0.25)

        # Card 02 — QC & warehouse capacity full from mid-Dey (VO cue ~23.4s -> lt ~8.35s)
        p2 = eo_expo(seg(lt, 8.0, 8.7))
        if p2 > 0.01:
            draw_lacquer_card(f, TEXT_LEFT, 805, CARD_W, 185, op * p2, top_accent=GOLD, slide_y=(1 - p2) * 24)
            put(f, rrect(68, 68, 6, GOLD, 0.95), TEXT_RIGHT - 28 - 68, 838, op * p2)
            put_text_center(f, "۰۲", F("Black", 34), OBSIDIAN, TEXT_RIGHT - 28 - 34, 834, op * p2, shadow=0.0)
            put_text_right(f, "تکمیل ظرفیت انبار و بازرسی", F("ExtraBold", 36), PARCHMENT, TEXT_RIGHT - 118, 832, op * p2, shadow=0.3)
            put_text_right(f, "شروع اوج شلوغی از اواسط دی‌ماه", F("SemiBold", 28), SAND, TEXT_RIGHT - 118, 902, op * p2, shadow=0.25)

    elif k == 3:
        # Scene 3: Vessel Cut-off risk
        op = eo_cubic(seg(lt, 0.10, 0.45)) * fade_out
        draw_chapter_tag(f, "هشدار کات‌آف کشتی", op)

        p1 = eo_expo(seg(lt, 0.15, 0.75))
        draw_lacquer_card(f, TEXT_LEFT, 410, CARD_W, 470, op * p1, top_accent=CRIMSON, slide_y=(1 - p1) * 26)
        if op * p1 > 0.02:
            put(f, rrect(68, 68, 6, CRIMSON, 0.95), TEXT_RIGHT - 32 - 68, 446, op * p1)
            put_text_center(f, "۰۳", F("Black", 34), PARCHMENT, TEXT_RIGHT - 32 - 34, 442, op * p1, shadow=0.2)
            put_text_right(f, "کات‌آف کشتی", F("Black", 52), PARCHMENT, TEXT_RIGHT - 122, 434, op * p1, shadow=0.4)
            put_text_right(f, "Vessel Cut-off", F("Bold", 28), GOLD, TEXT_RIGHT - 122, 516, op * p1, shadow=0.2, rtl=False)

            put(f, rrect(CARD_W - 72, 2, 1, GOLD, 0.45), TEXT_LEFT + 36, 580, op * p1)

            # Impact callout
            p2 = eo_cubic(seg(lt, 1.4, 2.1))
            put_text_right(f, "جا ماندن از آخرین کشتی پیش از عید", F("ExtraBold", 36), PARCHMENT, TEXT_RIGHT - 36, 616, op * p2, shadow=0.35)
            put_text_right(f, "تعویق حمل بار تا پس از تعطیلات", F("Bold", 34), GOLD, TEXT_RIGHT - 36, 692, op * p2, shadow=0.35)

            # Clean horizontal milestone strip inside card
            p3 = eo_cubic(seg(lt, 2.6, 3.3))
            strip_y = 776
            put(f, rrect(CARD_W - 72, 68, 6, OBSIDIAN, 0.85, border=CRIMSON, bw=1), TEXT_LEFT + 36, strip_y, op * p3)
            put_text_center(f, "بوکینگ  ·  تحویل به بندر  ·  کات‌آف نهایی", F("Bold", 28), SAND, TEXT_LEFT + CARD_W / 2.0, strip_y + 4, op * p3, shadow=0.2)

    elif k == 4:
        # Scene 4: 3 Practical Steps This Week
        op = eo_cubic(seg(lt, 0.10, 0.45)) * fade_out
        draw_chapter_tag(f, "۳ اقدام همین هفته", op)

        p0 = eo_expo(seg(lt, 0.15, 0.65))
        put_text_right(f, "همین هفته ۳ کار را ببندید", F("Black", 52), PARCHMENT, TEXT_RIGHT, 378, op * p0, shadow=0.6)

        steps = [
            (2.0, "۰۱", "تاریخ مکتوب کارخانه", "آخرین روز تولید و تاریخ دقیق بازگشایی", 488),
            (6.5, "۰۲", "رزرو زودهنگام حمل دی‌ماه", "تثبیت فضای کانتینر پیش از شلوغی بندر", 688),
            (9.2, "۰۳", "۵ تا ۷ روز برای بازرسی کالا", "برنامه‌ریزی بازرسی پیش از حمل (PSI)", 888),
        ]
        for delay, num, title, sub, yy in steps:
            pk = eo_expo(seg(lt, delay, delay + 0.65))
            if pk > 0.01:
                draw_lacquer_card(f, TEXT_LEFT, yy, CARD_W, 172, op * pk, top_accent=JADE, slide_y=(1 - pk) * 24)
                put(f, rrect(64, 64, 6, JADE, 0.95), TEXT_RIGHT - 28 - 64, yy + 32, op * pk)
                put_text_center(f, num, F("Black", 32), OBSIDIAN, TEXT_RIGHT - 28 - 32, yy + 28, op * pk, shadow=0.0)
                put_text_right(f, title, F("ExtraBold", 34), PARCHMENT, TEXT_RIGHT - 114, yy + 24, op * pk, shadow=0.3)
                put_text_right(f, sub, F("Medium", 26), SAND, TEXT_RIGHT - 114, yy + 94, op * pk, shadow=0.25)

    elif k == 5:
        # Scene 5: Closing CTA — linkwinco.com
        op = eo_cubic(seg(lt, 0.10, 0.55))
        draw_chapter_tag(f, "لینک‌وین تریدینگ", op)

        p1 = eo_expo(seg(lt, 0.20, 0.85))
        draw_lacquer_card(f, TEXT_LEFT, 430, CARD_W, 430, op * p1, top_accent=GOLD, slide_y=(1 - p1) * 26)
        if op * p1 > 0.02:
            put_text_center(f, "خرید، بازرسی و حمل مطمئن از چین", F("Black", 42), PARCHMENT, TEXT_LEFT + CARD_W / 2.0, 474, op * p1, shadow=0.4)
            put_text_center(f, "همراه بازرگانان در تأمین و لجستیک چین", F("Medium", 28), SAND, TEXT_LEFT + CARD_W / 2.0, 560, op * p1, shadow=0.3)
            put(f, rrect(CARD_W - 140, 3, 1, GOLD, 0.70), TEXT_LEFT + 70, 636, op * p1)
            p2 = eo_cubic(seg(lt, 1.4, 2.2))
            put_text_center(f, "linkwinco.com", F("Black", 56), GOLD, TEXT_LEFT + CARD_W / 2.0, 668, op * p2, shadow=0.45, rtl=False)
            put_text_center(f, "ذخیره کنید  ·  برای همکارتان بفرستید", F("Bold", 26), PARCHMENT, TEXT_LEFT + CARD_W / 2.0, 774, op * p2, shadow=0.3)

# ---------------- subtitles (locked to exact Orus VO timestamps) ----------------
SUBS = [
    (0.35,  3.75, "فقط شش هفته تا سال نو چینی ۲۰۲۷ باقی مانده؛"),
    (4.00,  6.65, "برنامه‌ی خرید و حملتان از چین را بسته‌اید؟"),
    (7.05,  9.65, "بر اساس تقویم رسمی شورای دولتی چین،"),
    (9.80, 14.95, "تعطیلات عید بهار از ۱۶ تا ۲۴ بهمن ۱۴۰۵، یعنی ۵ تا ۱۳ فوریه ۲۰۲۷ است."),
    (15.20, 18.30, "اما برای واردکنندگان، پنجره‌ی واقعی خیلی زودتر بسته می‌شود:"),
    (18.65, 23.05, "کارخانه‌ها ۱ تا ۲ هفته زودتر تولید را متوقف می‌کنند،"),
    (23.40, 26.80, "ظرفیت بازرسی کالا و انبارها از اواسط دی پر می‌شود،"),
    (27.00, 36.05, "و جا ماندن از کات‌آف کشتی، بار را تا بعد از تعطیلات عقب می‌اندازد."),
    (36.35, 38.35, "همین هفته سه کار را انجام دهید:"),
    (38.50, 42.85, "تاریخ آخرین روز تولید و بازگشایی کارخانه را مکتوب بگیرید،"),
    (43.05, 46.40, "فضای حمل دی‌ماه را زودتر رزرو کنید،"),
    (46.40, 49.95, "و ۵ تا ۷ روز برای بازرسی پیش از حمل زمان بگذارید."),
    (50.30, 53.35, "برای خرید، بازرسی و حمل مطمئن از چین،"),
    (53.50, 56.85, "به وب‌سایت لینک‌وین‌کو دات کام سر بزنید."),
]

def wrap_rtl(text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        cand = (cur + " " + w).strip()
        if text_width(cand, font, rtl=True) <= max_w or not cur:
            cur = cand
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def subtitles(frame, t):
    ft = F("SemiBold", 33)
    max_w = SUB_RIGHT - TEXT_LEFT - 44  # 716px, strictly inside x 100..860
    for a, b, txt in SUBS:
        if a <= t <= b:
            op = min(eo_cubic(seg(t, a, a + 0.14)), 1.0 - seg(t, b - 0.14, b))
            if op <= 0.01:
                return
            lines = wrap_rtl(txt, ft, max_w)
            lh = 50
            pad_x, pad_y = 24, 14
            bw = min(SUB_RIGHT - TEXT_LEFT, int(max(text_width(l, ft, rtl=True) for l in lines)) + pad_x * 2)
            bh = len(lines) * lh + pad_y * 2
            bx = SUB_RIGHT - bw
            by = SUB_BOTTOM - bh
            put(frame, rrect(bw, bh, 10, OBSIDIAN, 0.84, border=GOLD, bw=1), bx, by, op)
            for idx, l in enumerate(lines):
                put_text_right(frame, l, ft, PARCHMENT, SUB_RIGHT - pad_x, by + pad_y - 12 + idx * lh, op, shadow=0.35)
            return

# ---------------- official brand mark (all-white #F6F3EC, 66% opacity, drop shadow only) ----------------
def load_logo():
    im = Image.open(os.path.join(A, "logo-white.png")).convert("RGBA")
    arr = np.asarray(im).astype(np.float32) / 255.0
    # Soft drop shadow
    sh = Image.new("RGBA", (im.width + 24, im.height + 24), (0, 0, 0, 0))
    alpha = im.split()[3]
    blk = Image.new("RGBA", im.size, (0, 0, 0, 210))
    sh.paste(blk, (12, 12), alpha)
    sh = sh.filter(ImageFilter.GaussianBlur(5))
    sh_arr = np.asarray(sh).astype(np.float32) / 255.0
    return arr, sh_arr

LMK, LSH = load_logo()
LX, LY = 88 - 4, 1478 - 4

def shutter_dip(frame, t):
    for c in CUTS:
        if abs(t - c) <= 0.18:
            p = 1 - abs(t - c) / 0.18
            a = (p ** 1.7) * 0.34
            col = np.array(OBSIDIAN, np.float32) / 255.0
            frame[:] = frame * (1 - a) + col * a
            return

def compose(t):
    k = scene_of(t)
    s, e, clip = SC[k]
    for j, sc in enumerate(SC):
        if abs(j - k) > 1 and sc[2].cap is not None and sc[2] is not clip:
            sc[2].free()
    f = grade(clip.frame(t - s))
    for c in CUTS:
        if c - 0.18 < t < c:
            kn = scene_of(c + 0.01)
            sn, en, cn = SC[kn]
            g = grade(cn.frame(t - sn))
            w = 0.5 * seg(t, c - 0.18, c)
            f = f * (1 - w) + g * w
        elif c <= t < c + 0.18 and k > 0 and abs(SC[k][0] - c) < 1e-6:
            kp = k - 1
            sp, ep, cp = SC[kp]
            g = grade(cp.frame(t - sp))
            w = 0.5 * (1 - seg(t, c, c + 0.18))
            f = f * (1 - w) + g * w
    draw_progress_rail(f, t)
    scene_overlay(f, k, t)
    subtitles(f, t)
    lo = 0.66 * eo_cubic(clamp((t - 0.5) / 0.8))
    if lo > 0:
        put(f, LSH, LX - 12, LY - 12 + 2, lo)
        put(f, LMK, LX, LY, lo)
    f = f * eo_cubic(seg(t, 0.0, 0.30))
    f = f * (1 - 0.92 * seg(t, DUR - 0.45, DUR))
    shutter_dip(f, t)
    return f

GR = [np.random.default_rng(i).normal(0, 0.009, (H, W)).astype(np.float32) for i in range(8)]
def render_frame(i):
    t = i / FPS
    f = compose(t) + GR[i % 8][..., None]
    return np.clip(f * 255 + 0.5, 0, 255).astype(np.uint8)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(OUT, "video-silent.mp4")
    if len(sys.argv) > 2:
        qdir = os.path.join(OUT, "qc-frames")
        os.makedirs(qdir, exist_ok=True)
        for tt in [float(x) for x in sys.argv[2].split(",")]:
            img = Image.fromarray(render_frame(int(round(tt * FPS))))
            img.save(os.path.join(qdir, f"qc_{tt:05.2f}.jpg"), quality=92)
            print("Saved QC frame:", tt, flush=True)
        sys.exit()
    p = subprocess.Popen(
        ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
         "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
         "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p",
         "-profile:v", "high", "-movflags", "+faststart", out],
        stdin=subprocess.PIPE
    )
    for i in range(NF):
        p.stdin.write(render_frame(i).tobytes())
        if i % 120 == 0:
            print(f"frame {i}/{NF}", flush=True)
    p.stdin.close()
    p.wait()
    if p.returncode != 0:
        sys.exit(p.returncode)
    print("DONE:", out)
