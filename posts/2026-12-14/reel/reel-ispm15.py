"""LinkWin @linkwinco Persian Reel, 14 Dec 2026 — «مهر IPPC»: ISPM 15 wood packaging mark.

ART DIRECTION: "Kiln Stamp" — full-bleed real carpentry / timber-workshop footage (Mixkit Stock Video Free License)
  graded warm (honey highlights, walnut shadows) ending on a container-port shot for the export tip and end card.
  Overlays are CREAM "inspection label" cards with a burnt-orange left index tab and a small stamp-ring motif;
  the four parts of the IPPC mark appear as four label rows that slide in from the right one after another;
  the HT scene shows two big data readouts (۵۶ °C / ۳۰ دقیقه) counting up.
  Transitions: warm "kiln flash" — a soft honey-white exposure lift with a short cross-dissolve on the phrase cuts.
  Distinct from 11 Dec "Dock Scale" (navy/lime tickets), 12 Dec "Sample Pull" (umber documentary serif) and
  13 Dec "Horizon Ledger" (petrol/brass horizon line).
Palette: walnut #241710, cream #F5EDE0, honey #E9A23B, burnt orange #D4622A, kiln green #6DB58A, ash #CDBFAE.
Type: Vazirmatn (Black / ExtraBold / Bold / SemiBold / Medium).
Safe zones (Ali 13 Dec 2026): overlays right edge <= 880, subtitles <= 860, left >= 100; text inside y 285–1635.
Logo: official linkwin_mark signature, all-white #F6F3EC, 66 % opacity, drop shadow only, lower-left 88/1478, seal 50.
"""
import os, subprocess, sys, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = "/workspace/Linkwin-social"
OUT = os.path.join(ROOT, "posts", "2026-12-14", "reel")
A = os.path.join(OUT, "assets")
FOOT = "/workspace/lw-1214/reelwork"
W, H, FPS = 1080, 1920, 30
DUR = 29.6
NF = int(round(DUR * FPS))
WALNUT = (36, 23, 16); CREAM = (245, 237, 224); HONEY = (233, 162, 59); ORANGE = (212, 98, 42)
GREEN = (109, 181, 138); ASH = (205, 191, 174); INK = (42, 28, 20)
VF = "/home/box/.local/share/fonts/vazirmatn/"
TEXT_RIGHT = 880; SUB_RIGHT = 860; TEXT_LEFT = 100; SUB_BOTTOM = 1400

def F(name, sz): return ImageFont.truetype(VF + f"Vazirmatn-{name}.ttf", sz)
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def seg(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= a)
def eo_expo(x): return 1 - 2 ** (-10 * x) if x < 1 else 1.0
def eo_cubic(x): return 1 - (1 - x) ** 3
def eio_quart(x): return 8 * x ** 4 if x < .5 else 1 - (-2 * x + 2) ** 4 / 2
def back_out(x, s=1.4):
    x -= 1; return 1 + (s + 1) * x ** 3 + s * x ** 2

_tc = {}
def text_img(text, font, fill, alpha=255, rtl=True):
    key = (text, id(font), fill, alpha, rtl)
    if key in _tc: return _tc[key]
    asc, desc = font.getmetrics()
    kw = dict(direction="rtl", language="fa") if rtl else {}
    w = int(math.ceil(font.getlength(text, **kw))) + 24
    im = Image.new("RGBA", (w, asc + desc + 24), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((12, 12), text, font=font, fill=fill + (alpha,), **kw)
    bb = im.getbbox()
    arr = np.asarray(im).astype(np.float32) / 255.0
    _tc[key] = (arr, bb)
    return _tc[key]

def text_width(text, font, rtl=True):
    return font.getlength(text, direction="rtl", language="fa") if rtl else font.getlength(text)

def put(frame, lay, x, y, op=1.0):
    if op <= 0: return
    h, w = lay.shape[:2]
    ix, iy = int(math.floor(x)), int(math.floor(y)); fx, fy = x - ix, y - iy
    if fx > 1e-3 or fy > 1e-3:
        M = np.float32([[1, 0, fx], [0, 1, fy]])
        pad = np.zeros((h + 2, w + 2, 4), np.float32); pad[:h, :w] = lay
        lay = cv2.warpAffine(pad, M, (w + 2, h + 2), flags=cv2.INTER_LINEAR)
        h, w = lay.shape[:2]
    x0, y0 = max(ix, 0), max(iy, 0); x1, y1 = min(ix + w, W), min(iy + h, H)
    if x1 <= x0 or y1 <= y0: return
    sub = lay[y0 - iy:y1 - iy, x0 - ix:x1 - ix]
    a = sub[..., 3:4] * op
    frame[y0:y1, x0:x1] = frame[y0:y1, x0:x1] * (1 - a) + sub[..., :3] * a

def _shadow(frame, arr, x, y, op, shadow):
    if shadow:
        sh = np.zeros_like(arr); sh[..., 3] = cv2.GaussianBlur(arr[..., 3], (0, 0), 7) * shadow
        put(frame, sh, x, y + 3, op)

def put_text_right(frame, text, font, fill, right, top, op=1.0, shadow=0.55, rtl=True):
    arr, bb = text_img(text, font, fill, rtl=rtl)
    if bb is None: return 0
    x = right - bb[2]; y = top - bb[1]
    _shadow(frame, arr, x, y, op, shadow); put(frame, arr, x, y, op)
    return bb[2] - bb[0]

def put_text_left(frame, text, font, fill, left, top, op=1.0, shadow=0.55, rtl=True):
    arr, bb = text_img(text, font, fill, rtl=rtl)
    if bb is None: return 0
    x = left - bb[0]; y = top - bb[1]
    _shadow(frame, arr, x, y, op, shadow); put(frame, arr, x, y, op)
    return bb[2] - bb[0]

def put_text_center(frame, text, font, fill, cx, top, op=1.0, shadow=0.0, rtl=False):
    arr, bb = text_img(text, font, fill, rtl=rtl)
    if bb is None: return 0
    x = cx - (bb[0] + bb[2]) / 2; y = top - bb[1]
    _shadow(frame, arr, x, y, op, shadow); put(frame, arr, x, y, op)
    return bb[2] - bb[0]

def ink_h(text, font, rtl=True):
    arr, bb = text_img(text, font, (0, 0, 0), rtl=rtl)
    return bb[3] - bb[1]

def rrect(w, h, r, fill, alpha=1.0, outline=None, ow=2):
    S = 2
    im = Image.new("RGBA", (int(w * S), int(h * S)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w * S - 1, h * S - 1], radius=r * S, fill=tuple(fill) + (int(255 * alpha),),
                        outline=(tuple(outline) + (255,)) if outline else None, width=ow * S if outline else 0)
    im = im.resize((int(w), int(h)), Image.LANCZOS)
    return np.asarray(im).astype(np.float32) / 255.0

def rect(w, h, fill, alpha=1.0):
    a = np.zeros((int(h), int(w), 4), np.float32); a[..., :3] = np.array(fill, np.float32) / 255.0; a[..., 3] = alpha
    return a

def card_shadow(frame, x, y, w, h, op):
    sh = rrect(int(w), int(h), 22, (0, 0, 0), 0.45)
    pad = np.zeros((int(h) + 60, int(w) + 60, 4), np.float32); pad[30:30 + int(h), 30:30 + int(w)] = sh
    pad[..., 3] = cv2.GaussianBlur(pad[..., 3], (0, 0), 14)
    put(frame, pad, x - 30, y - 30 + 10, op)

# ---------------- footage ----------------
class Clip:
    def __init__(self, name, dur, cx0=0.5, cx1=0.5, z0=1.0, z1=1.05, off=0.0):
        self.name, self.dur, self.cx0, self.cx1, self.z0, self.z1, self.off = name, dur, cx0, cx1, z0, z1, off
        self.raw = None
    def load(self):
        if self.raw is not None: return
        # streaming decode (keeps memory low on the shared box) instead of holding the whole clip
        self.cap = cv2.VideoCapture(os.path.join(FOOT, self.name))
        self.sw = int(self.cap.get(cv2.CAP_PROP_FRAME_WIDTH)); self.sh = int(self.cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
        self.n = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
        self.pos = -1; self.cur = None
        self.raw = True
    def free(self):
        if getattr(self, "cap", None) is not None:
            self.cap.release(); self.cap = None
        self.raw = None; self.cur = None; self.pos = -1
    def read(self, i):
        if i < self.pos:   # rewind
            self.cap.release(); self.cap = cv2.VideoCapture(os.path.join(FOOT, self.name)); self.pos = -1
        while self.pos < i:
            ok, fr = self.cap.read()
            if not ok: break
            self.cur = cv2.cvtColor(fr, cv2.COLOR_BGR2RGB); self.pos += 1
        return self.cur
    def frame(self, t):
        self.load()
        i = int(clamp(round((t + self.off) * FPS), 0, self.n - 1))
        p = clamp(t / max(self.dur, 0.1))
        z = self.z0 + (self.z1 - self.z0) * p
        cx = self.cx0 + (self.cx1 - self.cx0) * p
        cw, ch = W / z, H / z
        x0 = clamp(cx * self.sw - cw / 2, 0, self.sw - cw)
        y0 = (self.sh - ch) / 2
        M = np.float32([[z, 0, -x0 * z], [0, z, -y0 * z]])
        out = cv2.warpAffine(self.read(i), M, (W, H), flags=cv2.INTER_LINEAR)
        return out.astype(np.float32) / 255.0

YYN = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
def grade(f, warm=1.0, dark=0.0, port=False):
    g = f.copy()
    lum = g @ np.array([0.299, 0.587, 0.114], np.float32)
    if not port:
        # warm timber grade: lift reds/greens in highlights, deepen walnut shadows
        g[..., 0] = g[..., 0] * 1.04 + 0.01
        g[..., 1] = g[..., 1] * 1.00
        g[..., 2] = g[..., 2] * 0.90
        g = lum[..., None] * 0.18 + g * 0.82
        sh = np.clip(1 - lum, 0, 1)[..., None]
        g = g * (1 - 0.25 * sh) + (np.array(WALNUT, np.float32) / 255.0) * 0.25 * sh
    else:
        g = lum[..., None] * 0.25 + g * 0.75
        sh = np.clip(1 - lum, 0, 1)[..., None]
        g = g * (1 - 0.18 * sh) + (np.array((30, 34, 40), np.float32) / 255.0) * 0.18 * sh
    g = (g - 0.5) * 1.07 + 0.5
    top = np.clip((0.40 - YYN) / 0.40, 0, 1) ** 1.4 * 0.42
    bot = np.clip((YYN - 0.50) / 0.50, 0, 1) ** 1.3 * 0.64
    g = g * (1 - top - bot)
    if dark: g = g * (1 - dark)
    return np.clip(g, 0, 1)

# scenes: (start, end, clip, port?) — cuts on VO phrase boundaries
CUTS = [2.86, 5.90, 10.58, 17.78, 22.60, 26.15]
SC = [
    (0.00, 2.86, Clip("fa-39696.mp4", 2.9, 0.17, 0.20, 1.00, 1.06), False),
    (2.86, 5.90, Clip("fa-39699.mp4", 3.1, 0.50, 0.55, 1.05, 1.00), False),
    (5.90, 10.58, Clip("fa-771.mp4", 4.7, 0.55, 0.50, 1.00, 1.05), False),
    (10.58, 17.78, Clip("fa-778.mp4", 7.2, 0.50, 0.54, 1.04, 1.00), False),
    (17.78, 22.60, Clip("fa-778.mp4", 4.9, 0.46, 0.50, 1.00, 1.05, off=3.0), False),
    (22.60, 26.15, Clip("fa-4445.mp4", 3.6, 0.50, 0.46, 1.05, 1.00), True),
    (26.15, DUR, Clip("fa-4011.mp4", 3.5, 0.50, 0.52, 1.00, 1.05), True),
]
def scene_of(t):
    for k, (s, e, c, p) in enumerate(SC):
        if s <= t < e: return k
    return len(SC) - 1

# ---------------- overlays ----------------
def label_card(frame, x, y, w, h, op=1.0, tab=ORANGE, slide=0.0):
    if op <= 0: return
    x = x + slide
    card_shadow(frame, x, y, w, h, op)
    put(frame, rrect(int(w), int(h), 20, CREAM, 0.95), x, y, op)
    # index tab on the right edge (RTL start)
    tab_l = rrect(16, int(h) - 28, 8, tab, 1.0)
    put(frame, tab_l, x + w - 26, y + 14, op)

def stamp_ring(frame, cx, cy, r, prog, col=ORANGE, op=1.0):
    """A circular stamp outline drawn clockwise, like an inspection stamp."""
    if prog <= 0: return
    S = 2
    im = Image.new("L", (W * S, H * S), 0)
    d = ImageDraw.Draw(im)
    d.arc([int((cx - r) * S), int((cy - r) * S), int((cx + r) * S), int((cy + r) * S)], start=-90, end=-90 + 360 * prog, fill=255, width=5 * S)
    m = np.asarray(im.resize((W, H), Image.LANCZOS)).astype(np.float32) / 255.0
    lay = np.zeros((H, W, 4), np.float32); lay[..., :3] = np.array(col, np.float32) / 255.0; lay[..., 3] = m
    put(frame, lay, 0, 0, op)

def scene_overlay(f, k, t):
    lt = t - SC[k][0]
    if k == 0:
        scrim = np.zeros((H, W), np.float32)
        cv2.ellipse(scrim, (520, 720), (560, 330), 0, 0, 360, 1.0, -1)
        scrim = cv2.GaussianBlur(scrim, (0, 0), 80) * 0.50
        f[:] = f * (1 - scrim[..., None])
        a = eo_expo(seg(lt, 0.10, 0.6))
        put_text_right(f, "پالت چوبی کالایتان", F("SemiBold", 60), CREAM, TEXT_RIGHT, 520 + 30 * (1 - a), a)
        a2 = back_out(seg(lt, 0.55, 1.15)) if lt > 0.55 else 0.0
        put_text_right(f, "مهر IPPC دارد؟", F("Black", 112), HONEY, TEXT_RIGHT, 620 + 40 * (1 - clamp(a2)), clamp(a2))
        stamp_ring(f, 250, 930, 92, eo_cubic(seg(lt, 1.2, 2.2)), HONEY, 0.9)
        put_text_center(f, "IPPC", F("Black", 58), HONEY, 250, 880, eo_cubic(seg(lt, 1.7, 2.3)), rtl=False)
    elif k == 1:
        a = eo_expo(seg(lt, 0.05, 0.5))
        label_card(f, 130, 520, 750, 330, a, tab=ORANGE, slide=60 * (1 - a))
        put_text_right(f, "بدون مهر IPPC", F("Black", 76), ORANGE, TEXT_RIGHT - 50, 560, a, shadow=0)
        a2 = eo_expo(seg(lt, 0.5, 1.0))
        put_text_right(f, "محموله ممکن است", F("Bold", 56), INK, TEXT_RIGHT - 50, 670, a2, shadow=0)
        put_text_right(f, "در گمرک معطل بماند", F("Bold", 56), INK, TEXT_RIGHT - 50, 745, a2, shadow=0)
    elif k == 2:
        a = eo_expo(seg(lt, 0.05, 0.5))
        # ISPM 15 standard chip
        chip_w = 300
        put(f, rrect(chip_w, 92, 46, HONEY, 0.96), TEXT_RIGHT - chip_w + 50 * (1 - a), 470, a)
        put_text_center(f, "ISPM 15", F("Black", 56), INK, TEXT_RIGHT - chip_w / 2 + 50 * (1 - a), 486, a, rtl=False)
        a2 = eo_expo(seg(lt, 0.4, 0.9))
        label_card(f, 130, 600, 750, 260, a2, tab=HONEY, slide=60 * (1 - a2))
        put_text_right(f, "بسته‌بندی چوبی باید", F("Bold", 58), INK, TEXT_RIGHT - 50, 640, a2, shadow=0)
        a3 = eo_expo(seg(lt, 0.9, 1.4))
        put_text_right(f, "تیمار و نشانه‌گذاری شود", F("Black", 60), ORANGE, TEXT_RIGHT - 50, 730, a3, shadow=0)
    elif k == 3:
        a = eo_expo(seg(lt, 0.05, 0.5))
        put_text_right(f, "مهر IPPC شامل ۴ بخش است", F("ExtraBold", 60), CREAM, TEXT_RIGHT, 400, a)
        rows = [("۱", "نماد IPPC", None), ("۲", "کد کشور", "XX"), ("۳", "کد تولیدکننده", "۰۰۰"), ("۴", "کد تیمار", "HT")]
        # times from VO words: نماد 11.43, کد کشور 12.80, تولیدکننده 13.90, تیمار/HT 15.28/16.41
        starts = [0.75, 2.10, 3.20, 4.60]
        for j, (num, txt, code) in enumerate(rows):
            aj = eo_expo(seg(lt, starts[j], starts[j] + 0.45))
            if aj <= 0: continue
            y = 500 + j * 128
            label_card(f, 130, y, 750, 108, aj, tab=ORANGE if j < 3 else GREEN, slide=70 * (1 - aj))
            put_text_right(f, txt, F("Bold", 50), INK, TEXT_RIGHT - 52, y + 24, aj, shadow=0)
            # number badge on the left side of the card
            put(f, rrect(64, 64, 32, WALNUT, 1.0), 160, y + 22, aj)
            put_text_center(f, num, F("Bold", 40), CREAM, 192, y + 30, aj, rtl=True)
            if code:
                cw = int(text_width(code, F("Black", 46), rtl=False)) + 44
                put(f, rrect(cw, 66, 14, HONEY if code != "HT" else GREEN, 1.0), 250, y + 21, aj)
                put_text_center(f, code, F("Black", 46), INK, 250 + cw / 2, y + 28, aj, rtl=False)
    elif k == 4:
        a = eo_expo(seg(lt, 0.05, 0.5))
        put_text_right(f, "تیمار حرارتی HT", F("ExtraBold", 64), CREAM, TEXT_RIGHT, 400, a)
        # two readout cards; VO: ۵۶ at 19.83, ۳۰ at 21.47
        a1 = eo_expo(seg(lt, 0.5, 1.0))
        label_card(f, 130, 510, 750, 190, a1, tab=ORANGE, slide=60 * (1 - a1))
        c1 = eo_cubic(seg(t, 19.75, 20.45))
        put_text_right(f, f"{int(round(56 * c1))}".translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")), F("Black", 130), ORANGE, TEXT_RIGHT - 50, 530, a1 * (c1 > 0), shadow=0)
        put_text_right(f, "درجه سلسیوس", F("Bold", 46), INK, 560, 560, a1, shadow=0)
        put_text_right(f, "دست‌کم، در تمام چوب", F("Medium", 34), (110, 90, 76), 560, 625, a1, shadow=0)
        a2 = eo_expo(seg(lt, 2.2, 2.7))
        label_card(f, 130, 725, 750, 190, a2, tab=GREEN, slide=60 * (1 - a2))
        c2 = eo_cubic(seg(t, 21.40, 22.05))
        put_text_right(f, f"{int(round(30 * c2))}".translate(str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")), F("Black", 130), (46, 128, 86), TEXT_RIGHT - 50, 745, a2 * (c2 > 0), shadow=0)
        put_text_right(f, "دقیقه پیوسته", F("Bold", 46), INK, 560, 775, a2, shadow=0)
        put_text_right(f, "بدون وقفه", F("Medium", 34), (110, 90, 76), 560, 840, a2, shadow=0)
    elif k == 5:
        a = eo_expo(seg(lt, 0.05, 0.5))
        label_card(f, 130, 520, 750, 320, a, tab=GREEN, slide=60 * (1 - a))
        put_text_right(f, "نکته کاربردی", F("Bold", 40), (46, 128, 86), TEXT_RIGHT - 50, 550, a, shadow=0)
        a2 = eo_expo(seg(lt, 0.35, 0.85))
        put_text_right(f, "قبل از بارگیری، از تأمین‌کننده", F("Bold", 50), INK, TEXT_RIGHT - 50, 620, a2, shadow=0)
        put_text_right(f, "بخواهید مهر IPPC را نشان دهد", F("Black", 52), ORANGE, TEXT_RIGHT - 50, 700, a2, shadow=0)
    elif k == 6:
        f[:] = f * (1 - 0.25 * eo_cubic(seg(lt, 0.0, 0.6)))
        a = eo_expo(seg(lt, 0.1, 0.7))
        END_RIGHT = 820
        put_text_right(f, "مهر IPPC را", F("Black", 92), CREAM, END_RIGHT, 400, a)
        a2 = eo_expo(seg(lt, 0.35, 0.95))
        put_text_right(f, "فراموش نکنید", F("Black", 92), HONEY, END_RIGHT, 520, a2)
        labels = [("ذخیره", 0.8), ("ارسال برای همکار", 1.15), ("دایرکت", 1.5)]
        for j, (lb, t0) in enumerate(labels):
            aj = eo_expo(seg(lt, t0, t0 + 0.45))
            y = 690 + j * 105
            wdt = int(text_width(lb, F("Bold", 42))) + 70
            put(f, rrect(wdt, 80, 40, HONEY if j != 2 else CREAM, 0.96), END_RIGHT - wdt + 40 * (1 - aj), y, aj)
            put_text_right(f, lb, F("Bold", 42), INK, END_RIGHT - 20 + 40 * (1 - aj), y + 14, aj, shadow=0)
        a3 = eo_expo(seg(lt, 1.9, 2.5))
        put_text_right(f, "linkwinco.com", F("ExtraBold", 58), CREAM, END_RIGHT, 1040, a3, rtl=False)

# subtitles synced to the retimed Behdad VO (pauses tightened, 1.17x rubberband) via ElevenLabs word alignment
SUBS = [
    (0.00, 2.88, ["پالت چوبی کالایتان مهر IPPC دارد؟"]),
    (2.88, 5.92, ["بدون آن، محموله ممکن است", "در گمرک معطل بماند."]),
    (5.92, 10.60, ["طبق ISPM 15، بسته‌بندی چوبی باید", "تیمار و نشانه‌گذاری شود."]),
    (10.60, 17.80, ["مهر باید نماد IPPC، کد کشور،", "کد تولیدکننده و کد تیمار", "مثل HT را داشته باشد."]),
    (17.80, 22.62, ["در تیمار HT، چوب دست‌کم", "به ۵۶ درجه می‌رسد و ۳۰ دقیقه می‌ماند."]),
    (22.62, 26.14, ["قبل از بارگیری، از تأمین‌کننده", "بخواهید مهر را نشان دهد."]),
    (26.14, 29.30, ["ذخیره کنید و برای همکارتان بفرستید."]),
]
def subtitles(f, t):
    for s, e, lines in SUBS:
        if s <= t < e:
            a = eo_cubic(seg(t, s, s + 0.22)) * (1 - seg(t, e - 0.15, e))
            font = F("SemiBold", 42); lh = 66
            total = lh * len(lines); top = SUB_BOTTOM - total
            band = np.zeros((H, W), np.float32)
            cv2.rectangle(band, (TEXT_LEFT - 20, int(top - 22)), (SUB_RIGHT + 20, SUB_BOTTOM + 20), 1.0, -1)
            band = cv2.GaussianBlur(band, (0, 0), 22) * 0.45 * a
            f[:] = f * (1 - band[..., None])
            for j, ln in enumerate(lines):
                put_text_right(f, ln, font, CREAM, SUB_RIGHT, top + j * lh, a, shadow=0.8)
            return

LOGO = Image.open(os.path.join(A, "logo-white.png")).convert("RGBA")
def logo_layers():
    a_ = LOGO.getchannel("A")
    sh = Image.new("RGBA", LOGO.size, (0, 0, 0, 0)); sh.putalpha(a_.point(lambda p: int(p * 0.55)))
    pad = Image.new("RGBA", (LOGO.size[0] + 24, LOGO.size[1] + 24), (0, 0, 0, 0)); pad.paste(sh, (12, 12))
    sh = pad.filter(ImageFilter.GaussianBlur(5))
    mk = Image.new("RGBA", LOGO.size, (246, 243, 236, 255)); mk.putalpha(a_)
    return np.asarray(sh).astype(np.float32) / 255.0, np.asarray(mk).astype(np.float32) / 255.0
LSH, LMK = logo_layers()
# asset has ~4 px transparent padding; seal height in asset = 50 px (rendered at --lw-sig-h:50px)
LX, LY = 88 - 4, 1478 - 4

def kiln_flash(frame, t):
    for c in CUTS:
        if abs(t - c) <= 0.22:
            p = 1 - abs(t - c) / 0.22
            a = (p ** 1.6) * 0.55
            col = np.array((255, 214, 160), np.float32) / 255.0
            frame[:] = frame * (1 - a) + col * a
            return

def compose(t):
    k = scene_of(t)
    s, e, clip, port = SC[k]
    for j, sc in enumerate(SC):
        if abs(j - k) > 1 and sc[2].raw is not None and sc[2] is not clip: sc[2].free()
    f = grade(clip.frame(t - s), port=port)
    # cross-dissolve into next scene over the flash
    for c in CUTS:
        if c - 0.22 < t < c:
            kn = scene_of(c + 0.01)
            sn, en, cn, pn = SC[kn]
            g = grade(cn.frame(t - sn), port=pn)
            w = 0.5 * seg(t, c - 0.22, c)
            f = f * (1 - w) + g * w
        elif c <= t < c + 0.22 and k > 0 and abs(SC[k][0] - c) < 1e-6:
            kp = k - 1
            sp, ep, cp, pp = SC[kp]
            g = grade(cp.frame(t - sp), port=pp)
            w = 0.5 * (1 - seg(t, c, c + 0.22))
            f = f * (1 - w) + g * w
    scene_overlay(f, k, t)
    subtitles(f, t)
    lo = 0.66 * eo_cubic(clamp((t - 0.6) / 0.9))
    if lo > 0:
        put(f, LSH, LX - 12, LY - 12 + 2, lo)
        put(f, LMK, LX, LY, lo)
    f = f * eo_cubic(seg(t, 0.0, 0.35))
    f = f * (1 - 0.9 * seg(t, DUR - 0.5, DUR))
    kiln_flash(f, t)
    return f

GR = [np.random.default_rng(i).normal(0, 0.012, (H, W)).astype(np.float32) for i in range(8)]
def render_frame(i):
    t = i / FPS
    f = compose(t)
    f = f + GR[i % 8][..., None]
    return np.clip(f * 255 + 0.5, 0, 255).astype(np.uint8)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(OUT, "video-silent.mp4")
    if len(sys.argv) > 2:
        os.makedirs("/workspace/lw-1214/reelwork/prev", exist_ok=True)
        for tt in [float(x) for x in sys.argv[2].split(",")]:
            Image.fromarray(render_frame(int(round(tt * FPS)))).save(f"/workspace/lw-1214/reelwork/prev/fa_{tt:05.2f}.jpg", quality=92)
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-profile:v", "high", "-movflags", "+faststart", out],
                         stdin=subprocess.PIPE)
    for i in range(NF):
        p.stdin.write(render_frame(i).tobytes())
        if i % 60 == 0: print(i, NF, flush=True)
    p.stdin.close(); p.wait()
