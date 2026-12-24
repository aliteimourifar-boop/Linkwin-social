"""LinkWin @linkwinco_fa Persian Reel, 24 Dec 2026 (published 25 Dec 2026) — «بارنامه اورجینال، تلکس ریلیز یا Sea Waybill؟»

ART DIRECTION: "Release Folio" — Midnight Slate & Champagne Sand.
  Full-bleed live-action maritime / container-port / contract-signing footage (Mixkit Stock Video Free License)
  graded cool obsidian-indigo shadows (#0C1829) with crisp champagne-sand highlights (#EAE3D2).
  Overlays are frosted dark-slate horizontal release-channel cards (#0F1E33 at 88% alpha, 1px champagne border)
  with color-coded RTL vertical pillars: cerulean-teal (#2E9BB8) for Original B/L, amber-gold (#E5A93B) for
  Telex Release, emerald-mint (#4CC39B) for Sea Waybill, coral-terracotta (#D96B52) for the pre-settlement tip.
  Distinct from recent Reels in video-log.md.
Type: Vazirmatn (Black / ExtraBold / Bold / SemiBold / Medium).
Safe zones (Ali 13 Dec 2026): overlays x 100..880, subtitles x 100..860, y inside 4:5 band 285..1600.
Logo: official linkwin_mark signature, all-white #F6F3EC, 66% opacity, drop shadow only, lower-left 88/1478, seal 50.
"""
import os, subprocess, sys, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = "/workspace/Linkwin-social"
OUT = os.path.join(ROOT, "posts", "2026-12-24", "fa", "reel")
A = os.path.join(OUT, "assets")
FOOT = "/workspace/lw-1224/reelwork"
W, H, FPS = 1080, 1920, 30
DUR = 29.80
NF = int(round(DUR * FPS))

# Palette — Midnight Slate & Champagne Sand
NAVY_DEEP = (12, 24, 41)       # #0C1829
CARD_BG   = (15, 30, 51)       # #0F1E33
CHAMPAGNE = (234, 227, 210)    # #EAE3D2
IVORY     = (248, 245, 238)    # #F8F5EE
MUTED     = (186, 198, 214)    # #BAC6D6
CERULEAN  = (46, 155, 184)     # #2E9BB8 (Original B/L)
AMBER     = (229, 169, 59)     # #E5A93B (Telex Release)
EMERALD   = (76, 195, 155)     # #4CC39B (Sea Waybill)
CORAL     = (217, 107, 82)     # #D96B52 (Caution / Tip)

VF = "/home/box/.local/share/fonts/vazirmatn/"
TEXT_LEFT = 100
TEXT_RIGHT = 880
SUB_RIGHT = 860
SUB_BOTTOM = 1385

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
    w = int(math.ceil(font.getlength(text, **kw))) + 24
    im = Image.new("RGBA", (w, asc + desc + 24), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((12, 12), text, font=font, fill=fill + (alpha,), **kw)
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
    x = x_right - (w - 12)
    if shadow:
        sh = np.zeros_like(arr)
        sh[..., 3] = cv2.GaussianBlur(arr[..., 3], (0, 0), 7) * shadow
        put(frame, sh, x, y + 3, op)
    put(frame, arr, x, y, op)

def put_text_center(frame, text, font, fill, cx, y, op=1.0, shadow=0.0, rtl=True):
    if op <= 0:
        return
    arr = text_img(text, font, fill, 255, rtl=rtl)
    x = cx - arr.shape[1] / 2
    if shadow:
        sh = np.zeros_like(arr)
        sh[..., 3] = cv2.GaussianBlur(arr[..., 3], (0, 0), 6) * shadow
        put(frame, sh, x, y + 3, op)
    put(frame, arr, x, y, op)

_rc = {}
def rrect(w, h, r, fill, alpha=1.0, border=None, bw=1):
    key = (w, h, r, fill, round(alpha, 3), border, bw)
    if key in _rc:
        return _rc[key]
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], radius=r, fill=fill + (int(round(255 * alpha)),),
                        outline=(border + (115,)) if border else None, width=bw if border else 0)
    arr = np.asarray(im).astype(np.float32) / 255.0
    _rc[key] = arr
    return arr

def card_shadow(frame, x, y, w, h, op=1.0):
    pad = np.zeros((int(h) + 60, int(w) + 60, 4), np.float32)
    pad[30:30 + int(h), 30:30 + int(w), 3] = 0.45
    pad[..., 3] = cv2.GaussianBlur(pad[..., 3], (0, 0), 18)
    put(frame, pad, x - 30, y - 30 + 12, op)

def folio_card(frame, x, y, w, h, op=1.0, accent=CERULEAN, slide=0.0):
    if op <= 0:
        return
    x = x + slide
    card_shadow(frame, x, y, w, h, op)
    put(frame, rrect(int(w), int(h), 22, CARD_BG, 0.89, border=CHAMPAGNE, bw=2), x, y, op)
    # RTL right-edge vertical accent pillar
    put(frame, rrect(12, int(h) - 36, 6, accent, 1.0), x + w - 24, y + 18, op)

# ---------------- footage ----------------
class Clip:
    def __init__(self, name, dur, cx0=0.5, cx1=0.5, z0=1.0, z1=1.05, off=0.0):
        self.name, self.dur, self.cx0, self.cx1, self.z0, self.z1, self.off = name, dur, cx0, cx1, z0, z1, off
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
        self.sfps = self.cap.get(cv2.CAP_PROP_FPS) or 30.0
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
        i = int(clamp(round((t + self.off) * self.sfps), 0, max(0, self.n - 1)))
        p = clamp(t / max(self.dur, 0.1))
        z = self.z0 + (self.z1 - self.z0) * p
        cx = self.cx0 + (self.cx1 - self.cx0) * p
        # Scale source so it fills 1080x1920 cleanly (cover fit)
        scale_base = max(W / self.sw, H / self.sh)
        s = scale_base * z
        cw, ch = W / s, H / s
        x0 = clamp(cx * self.sw - cw / 2, 0, max(0, self.sw - cw))
        y0 = max(0, (self.sh - ch) / 2)
        M = np.float32([[s, 0, -x0 * s], [0, s, -y0 * s]])
        out = cv2.warpAffine(self.read(i), M, (W, H), flags=cv2.INTER_LINEAR)
        return out.astype(np.float32) / 255.0

YYN = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
def grade(f, dark=0.14):
    g = f.copy()
    lum = g @ np.array([0.299, 0.587, 0.114], np.float32)
    # Cool midnight-slate shadow tint, warm champagne highlights
    g[..., 0] = g[..., 0] * 0.96
    g[..., 1] = g[..., 1] * 0.99
    g[..., 2] = g[..., 2] * 1.05
    g = lum[..., None] * 0.22 + g * 0.78
    sh = np.clip(1 - lum, 0, 1)[..., None]
    g = g * (1 - 0.34 * sh) + (np.array(NAVY_DEEP, np.float32) / 255.0) * 0.34 * sh
    g = (g - 0.5) * 1.08 + 0.5
    # Readability gradients top and bottom
    top = np.clip((0.38 - YYN) / 0.38, 0, 1) ** 1.4 * 0.45
    bot = np.clip((YYN - 0.48) / 0.52, 0, 1) ** 1.25 * 0.68
    g = g * (1 - top - bot)
    if dark:
        g = g * (1 - dark)
    return np.clip(g, 0, 1)

# 6 scenes locked to Behdad VO phrase pauses
CUTS = [4.90, 10.60, 16.88, 21.84, 26.82]
SC = [
    (0.00, 4.90, Clip("v_35347.mp4", 4.90, 0.48, 0.54, 1.00, 1.06, off=2.0)),
    (4.90, 10.60, Clip("v_28362.mp4", 5.70, 0.50, 0.46, 1.00, 1.05, off=0.5)),
    (10.60, 16.88, Clip("v_31011.mp4", 6.28, 0.48, 0.54, 1.02, 1.07, off=0.0)),
    (16.88, 21.84, Clip("v_4450.mp4", 4.96, 0.52, 0.46, 1.00, 1.05, off=1.0)),
    (21.84, 26.82, Clip("v_30979.mp4", 4.98, 0.46, 0.54, 1.00, 1.05, off=0.5)),
    (26.82, DUR,  Clip("v_35869.mp4", 3.00, 0.50, 0.53, 1.00, 1.04, off=3.0)),
]

def scene_of(t):
    for k, (s, e, c) in enumerate(SC):
        if s <= t < e:
            return k
    return len(SC) - 1

def scene_overlay(f, k, t):
    s, e, _ = SC[k]
    lt = t - s
    if k == 0:
        # Hook — safe zone y=390..940, x=110..880
        a0 = eo_expo(seg(lt, 0.05, 0.55))
        # Subtle top category chip
        chip_txt = "مستندات حمل دریایی"
        cw = int(text_width(chip_txt, F("Bold", 34))) + 56
        put(f, rrect(cw, 66, 33, CARD_BG, 0.86, border=AMBER, bw=2), TEXT_RIGHT - cw, 350, a0)
        put_text_right(f, chip_txt, F("Bold", 34), AMBER, TEXT_RIGHT - 28, 351, a0, shadow=0)

        a1 = eo_expo(seg(lt, 0.18, 0.72))
        put_text_right(f, "بار به بندر رسیده،", F("Black", 78), IVORY, TEXT_RIGHT, 445, a1)
        a2 = eo_expo(seg(lt, 0.42, 0.95))
        put_text_right(f, "اما ترخیص گیر کرده؟", F("Black", 78), AMBER, TEXT_RIGHT, 550, a2)

        # 3 document pills sliding in when "فرق این سه سند را بدانید" starts (~3.1s)
        pills = [
            ("۱. بارنامه اورجینال", CERULEAN, 2.95),
            ("۲. تلکس ریلیز", AMBER, 3.25),
            ("۳. Sea Waybill", EMERALD, 3.55),
        ]
        for j, (label, col, t0) in enumerate(pills):
            aj = eo_expo(seg(lt, t0, t0 + 0.42))
            if aj > 0:
                y = 700 + j * 96
                folio_card(f, 160, y, 720, 78, aj, accent=col, slide=55 * (1 - aj))
                put_text_right(f, label, F("Bold", 40), IVORY, TEXT_RIGHT - 42 + 55 * (1 - aj), y + 7, aj, shadow=0)

    elif k == 1:
        # Original B/L card
        a = eo_expo(seg(lt, 0.05, 0.55))
        folio_card(f, 110, 405, 770, 500, a, accent=CERULEAN, slide=65 * (1 - a))
        # Badge
        put(f, rrect(78, 56, 14, CERULEAN, 1.0), 148, 442, a)
        put_text_center(f, "۰۱", F("Black", 36), NAVY_DEEP, 187, 439, a, rtl=True)
        put_text_right(f, "بارنامه‌ی اورجینال", F("Black", 58), IVORY, TEXT_RIGHT - 46, 434, a, shadow=0)
        put_text_right(f, "Original Bill of Lading", F("SemiBold", 30), CERULEAN, TEXT_RIGHT - 46, 514, a, shadow=0, rtl=False)

        a1 = eo_expo(seg(lt, 0.55, 1.05))
        put_text_right(f, "• سند مالکیت کالا (Document of Title)", F("Bold", 38), CHAMPAGNE, TEXT_RIGHT - 46, 595, a1, shadow=0)
        a2 = eo_expo(seg(lt, 1.65, 2.20))
        put_text_right(f, "• آزادسازی بار فقط با تحویل اصل کاغذی", F("Bold", 38), IVORY, TEXT_RIGHT - 46, 680, a2, shadow=0)
        a3 = eo_expo(seg(lt, 2.75, 3.30))
        put_text_right(f, "• مناسب معاملات با اعتبار اسنادی یا خریدار جدید", F("Medium", 34), MUTED, TEXT_RIGHT - 46, 770, a3, shadow=0)

    elif k == 2:
        # Telex Release card
        a = eo_expo(seg(lt, 0.05, 0.55))
        folio_card(f, 110, 405, 770, 500, a, accent=AMBER, slide=65 * (1 - a))
        put(f, rrect(78, 56, 14, AMBER, 1.0), 148, 442, a)
        put_text_center(f, "۰۲", F("Black", 36), NAVY_DEEP, 187, 439, a, rtl=True)
        put_text_right(f, "تلکس ریلیز", F("Black", 58), IVORY, TEXT_RIGHT - 46, 434, a, shadow=0)
        put_text_right(f, "Telex Release (Surrendered B/L)", F("SemiBold", 30), AMBER, TEXT_RIGHT - 46, 514, a, shadow=0, rtl=False)

        a1 = eo_expo(seg(lt, 0.55, 1.05))
        put_text_right(f, "• اصل بارنامه در مبدأ به کشتیرانی تحویل می‌شود", F("Bold", 33), CHAMPAGNE, TEXT_RIGHT - 46, 595, a1, shadow=0)
        a2 = eo_expo(seg(lt, 2.15, 2.70))
        put_text_right(f, "• پیام آزادسازی الکترونیکی به بندر مقصد", F("Bold", 38), IVORY, TEXT_RIGHT - 46, 685, a2, shadow=0)
        a3 = eo_expo(seg(lt, 3.45, 4.00))
        put_text_right(f, "• بدون نیاز به پست کاغذی؛ سریع‌تر و بی‌معطلی", F("Medium", 34), MUTED, TEXT_RIGHT - 46, 775, a3, shadow=0)

    elif k == 3:
        # Sea Waybill card
        a = eo_expo(seg(lt, 0.05, 0.55))
        folio_card(f, 110, 405, 770, 500, a, accent=EMERALD, slide=65 * (1 - a))
        put(f, rrect(78, 56, 14, EMERALD, 1.0), 148, 442, a)
        put_text_center(f, "۰۳", F("Black", 36), NAVY_DEEP, 187, 439, a, rtl=True)
        put_text_right(f, "سی وِی‌بیل", F("Black", 58), IVORY, TEXT_RIGHT - 46, 434, a, shadow=0)
        put_text_right(f, "Sea Waybill (Non-Negotiable)", F("SemiBold", 30), EMERALD, TEXT_RIGHT - 46, 514, a, shadow=0, rtl=False)

        a1 = eo_expo(seg(lt, 0.50, 1.00))
        put_text_right(f, "• سند مالکیت نیست (غیرقابل انتقال)", F("Bold", 38), CHAMPAGNE, TEXT_RIGHT - 46, 595, a1, shadow=0)
        a2 = eo_expo(seg(lt, 1.65, 2.20))
        put_text_right(f, "• تحویل مستقیم به نام گیرنده بدون اصل کاغذی", F("Bold", 36), IVORY, TEXT_RIGHT - 46, 685, a2, shadow=0)
        a3 = eo_expo(seg(lt, 2.75, 3.30))
        put_text_right(f, "• مناسب تأمین‌کنندگان معتمد یا تسویه کامل", F("Medium", 34), MUTED, TEXT_RIGHT - 46, 775, a3, shadow=0)

    elif k == 4:
        # Practical Tip card
        a = eo_expo(seg(lt, 0.05, 0.55))
        folio_card(f, 110, 440, 770, 400, a, accent=CORAL, slide=65 * (1 - a))
        put_text_right(f, "نکته‌ی کلیدی پیش از تسویه", F("ExtraBold", 44), CORAL, TEXT_RIGHT - 46, 478, a, shadow=0)
        a1 = eo_expo(seg(lt, 0.45, 0.95))
        put_text_right(f, "نوع بارنامه را پیش از پرداخت نهایی", F("Bold", 40), IVORY, TEXT_RIGHT - 46, 565, a1, shadow=0)
        put_text_right(f, "و متناسب با اعتماد به فروشنده تعیین کنید", F("Black", 37), CHAMPAGNE, TEXT_RIGHT - 46, 648, a1, shadow=0)
        a2 = eo_expo(seg(lt, 1.40, 1.95))
        put_text_right(f, "انتخاب درست = جلوگیری از دموراژ و معطلی بندر", F("Medium", 34), MUTED, TEXT_RIGHT - 46, 745, a2, shadow=0)

    elif k == 5:
        # CTA End Card — END_RIGHT = 820 (extra clear of right UI)
        f[:] = f * (1 - 0.28 * eo_cubic(seg(lt, 0.0, 0.5)))
        END_RIGHT = 820
        a = eo_expo(seg(lt, 0.08, 0.55))
        put_text_right(f, "انتخاب درست بارنامه،", F("Black", 74), IVORY, END_RIGHT, 395, a)
        a2 = eo_expo(seg(lt, 0.28, 0.78))
        put_text_right(f, "ترخیص بی‌دردسر", F("Black", 76), AMBER, END_RIGHT, 495, a2)
        labels = [("ذخیره برای خرید بعدی", 0.55, AMBER), ("ارسال برای همکار", 0.85, CHAMPAGNE), ("دایرکت برای مشاوره حمل", 1.15, IVORY)]
        for j, (lb, t0, col) in enumerate(labels):
            aj = eo_expo(seg(lt, t0, t0 + 0.42))
            y = 655 + j * 98
            wdt = int(text_width(lb, F("Bold", 38))) + 64
            put(f, rrect(wdt, 76, 38, col, 0.96), END_RIGHT - wdt + 40 * (1 - aj), y, aj)
            put_text_right(f, lb, F("Bold", 38), NAVY_DEEP, END_RIGHT - 26 + 40 * (1 - aj), y + 5, aj, shadow=0)
        a3 = eo_expo(seg(lt, 1.45, 2.00))
        put_text_right(f, "linkwinco.com", F("ExtraBold", 54), CHAMPAGNE, END_RIGHT, 995, a3, rtl=False)

# Burned-in Vazirmatn Persian subtitles synced to 1.20x Behdad VO
SUBS = [
    (0.00, 2.95, ["بارتان به بندر رسیده، اما ترخیص گیر کرده؟"]),
    (3.10, 4.88, ["فرق این سه سند را بدانید."]),
    (4.92, 10.55, ["بارنامه‌ی اورجینال، سند مالکیت است", "و تا تحویل اصلِ کاغذی، بار آزاد نمی‌شود."]),
    (10.65, 16.82, ["در تلکس ریلیز، اصل بارنامه در مبدأ تحویل", "خط کشتیرانی می‌شود تا ترخیص الکترونیکی شود."]),
    (16.92, 21.78, ["سی وِی‌بیل سند مالکیت نیست و بار", "مستقیم به گیرنده تحویل می‌شود."]),
    (21.88, 26.75, ["نوع بارنامه را پیش از تسویه و متناسب با", "اعتماد به فروشنده انتخاب کنید."]),
    (26.85, 29.40, ["ذخیره کنید و برای همکارتان بفرستید."]),
]

def subtitles(f, t):
    for s, e, lines in SUBS:
        if s <= t < e:
            a = eo_cubic(seg(t, s, s + 0.20)) * (1 - seg(t, e - 0.14, e))
            font = F("SemiBold", 36)
            lh = 58
            total = lh * len(lines)
            top = SUB_BOTTOM - total
            # Clean rounded dark pill strictly inside x=100..860
            pad_x = 22
            max_w = max(int(text_width(ln, font)) for ln in lines)
            box_w = min(SUB_RIGHT - TEXT_LEFT, max_w + pad_x * 2)
            box_x = SUB_RIGHT - box_w
            put(f, rrect(box_w, total + 28, 18, NAVY_DEEP, 0.78), box_x, top - 14, a)
            for j, ln in enumerate(lines):
                put_text_right(f, ln, font, IVORY, SUB_RIGHT - pad_x, top + j * lh - 6, a, shadow=0.35)
            return

# Official all-white LinkWin mark (#F6F3EC, 66% opacity, drop-shadow only, lower-left 88/1478, seal 50)
LOGO = Image.open(os.path.join(A, "logo-white.png")).convert("RGBA")
def logo_layers():
    a_ = LOGO.split()[3]
    pad = Image.new("RGBA", (LOGO.width + 24, LOGO.height + 24), (0, 0, 0, 0))
    sh_a = Image.new("RGBA", LOGO.size, (0, 0, 0, 210))
    sh_a.putalpha(a_.point(lambda v: int(v * 0.7)))
    pad.paste(sh_a, (12, 12))
    sh = pad.filter(ImageFilter.GaussianBlur(5))
    mk = Image.new("RGBA", LOGO.size, (246, 243, 236, 255))
    mk.putalpha(a_)
    return np.asarray(sh).astype(np.float32) / 255.0, np.asarray(mk).astype(np.float32) / 255.0

LSH, LMK = logo_layers()
LX, LY = 88 - 4, 1478 - 4

def shutter_dip(frame, t):
    for c in CUTS:
        if abs(t - c) <= 0.18:
            p = 1 - abs(t - c) / 0.18
            a = (p ** 1.7) * 0.35
            col = np.array(NAVY_DEEP, np.float32) / 255.0
            frame[:] = frame * (1 - a) + col * a
            return

def compose(t):
    k = scene_of(t)
    s, e, clip = SC[k]
    for j, sc in enumerate(SC):
        if abs(j - k) > 1 and sc[2].cap is not None and sc[2] is not clip:
            sc[2].free()
    f = grade(clip.frame(t - s))
    # Cross-dissolve at scene cuts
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

GR = [np.random.default_rng(i).normal(0, 0.010, (H, W)).astype(np.float32) for i in range(8)]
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
        if i % 90 == 0:
            print(f"frame {i}/{NF}", flush=True)
    p.stdin.close()
    p.wait()
    if p.returncode != 0:
        sys.exit(p.returncode)
    print("DONE:", out)
