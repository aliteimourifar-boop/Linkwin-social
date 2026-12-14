"""LinkWin @linkwinco_en English Reel, 14 Dec 2026 — letter of credit document examination (UCP 600 Art. 14).

ART DIRECTION: "Clearing Desk" — opens on a real container-ship shot (shipped), moves through real office footage of
  accounts, documents and a finance meeting (Mixkit Stock Video Free License), cool daylight grade (clean whites,
  slate shadows). Overlays are white DOCUMENT SHEETS with a folded top-right corner and a thin cobalt header rule;
  key figures (5 BANKING DAYS, 21 CALENDAR DAYS) land as large numerals on the sheet; a checklist ticks off.
  Transitions: a soft vertical "page turn" light wipe travelling left → right on phrase cuts.
  Distinct from the Persian 14 Dec "Kiln Stamp" (warm timber, cream labels) and from 13 Dec "Horizon Ledger".
Palette: ink navy #0E1B2E, paper #FBFBF8, cobalt #2F6BFF, mint #3CC39A, amber #F2A93B, slate #5C6B80.
Type: Manrope (English) — variable, weights 500–800.
Safe zones: overlays right edge <= 880, subtitles <= 860, left >= 100; text inside y 285–1635.
Logo: official linkwin_mark signature, all-white #F6F3EC, 66 % opacity, drop shadow only, lower-left 88/1478, seal 50.
"""
import os, subprocess, sys, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os, subprocess, sys, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = "/workspace/Linkwin-social"
OUT = os.path.join(ROOT, "posts", "2026-12-14", "en", "reel")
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

NAVY = (14, 27, 46); PAPER = (251, 251, 248); COBALT = (47, 107, 255); MINT = (60, 195, 154)
AMBER = (242, 169, 59); SLATE = (92, 107, 128); WHITE = (255, 255, 255)
MF = "/usr/share/fonts/truetype/sand-box/google/Manrope/Manrope-VariableFont_wght.ttf"
_fc = {}
def EF(weight, sz):
    key = (weight, sz)
    if key not in _fc:
        f = ImageFont.truetype(MF, sz)
        try: f.set_variation_by_axes([weight])
        except Exception: pass
        _fc[key] = f
    return _fc[key]

def grade_en(f, dark=0.0):
    g = f.copy()
    lum = g @ np.array([0.299, 0.587, 0.114], np.float32)
    g = lum[..., None] * 0.22 + g * 0.78
    g[..., 2] = g[..., 2] * 1.03
    g[..., 0] = g[..., 0] * 0.98
    g = (g - 0.5) * 1.06 + 0.5
    sh = np.clip(1 - lum, 0, 1)[..., None]
    g = g * (1 - 0.20 * sh) + (np.array(NAVY, np.float32) / 255.0) * 0.20 * sh
    top = np.clip((0.40 - YYN) / 0.40, 0, 1) ** 1.4 * 0.40
    bot = np.clip((YYN - 0.50) / 0.50, 0, 1) ** 1.3 * 0.62
    g = g * (1 - top - bot)
    if dark: g = g * (1 - dark)
    return np.clip(g, 0, 1)

# phrase boundaries of the retimed Logan VO
CUTS = [3.65, 7.65, 11.75, 19.20, 22.15, 26.20]
SC = [
    (0.00, 3.65, Clip("en-4011.mp4", 3.7, 0.50, 0.46, 1.00, 1.06)),
    (3.65, 7.65, Clip("en-4533.mp4", 4.0, 0.55, 0.50, 1.04, 1.00)),
    (7.65, 11.75, Clip("en-42642.mp4", 4.1, 0.42, 0.46, 1.00, 1.05)),
    (11.75, 19.20, Clip("en-4835.mp4", 7.5, 0.50, 0.55, 1.04, 1.00)),
    (19.20, 22.15, Clip("en-4953.mp4", 3.0, 0.50, 0.50, 1.00, 1.05)),
    (22.15, 26.20, Clip("en-4547.mp4", 4.1, 0.50, 0.46, 1.05, 1.00)),
    (26.20, DUR, Clip("en-4450.mp4", 3.4, 0.50, 0.53, 1.00, 1.05)),
]
def scene_of(t):
    for k, (s, e, c) in enumerate(SC):
        if s <= t < e: return k
    return len(SC) - 1

# left-aligned English text helpers
def put_en_left(frame, text, font, fill, left, top, op=1.0, shadow=0.5):
    return put_text_left(frame, text, font, fill, left, top, op, shadow, rtl=False)
def en_w(text, font): return font.getlength(text)

def sheet(frame, x, y, w, h, op=1.0, accent=COBALT, slide=0.0, fold=46):
    """white document sheet with a folded top-right corner and a thin accent rule at the top"""
    if op <= 0: return
    y = y + slide
    card_shadow(frame, x, y, w, h, op)
    S = 2
    im = Image.new("RGBA", (int(w * S), int(h * S)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    W2, H2, r = w * S, h * S, 18 * S
    pts = [(r, 0), (W2 - fold * S, 0), (W2, fold * S), (W2, H2 - r), (W2 - r, H2), (r, H2), (0, H2 - r), (0, r)]
    d.polygon(pts, fill=PAPER + (244,))
    d.polygon([(W2 - fold * S, 0), (W2 - fold * S, fold * S), (W2, fold * S)], fill=(214, 222, 234, 255))
    d.rounded_rectangle([28 * S, 26 * S, 28 * S + 120 * S, 32 * S], radius=3 * S, fill=accent + (255,))
    im = im.resize((int(w), int(h)), Image.LANCZOS)
    put(frame, np.asarray(im).astype(np.float32) / 255.0, x, y, op)

def tick(frame, cx, cy, prog, col=MINT, size=34, op=1.0):
    if prog <= 0: return
    lay = np.zeros((H, W, 4), np.float32)
    m = np.zeros((H, W), np.uint8)
    p0 = (int(cx - size * 0.5), int(cy)); p1 = (int(cx - size * 0.12), int(cy + size * 0.38)); p2 = (int(cx + size * 0.55), int(cy - size * 0.42))
    if prog < 0.45:
        q = prog / 0.45
        pe = (int(p0[0] + (p1[0] - p0[0]) * q), int(p0[1] + (p1[1] - p0[1]) * q))
        cv2.line(m, p0, pe, 255, 8, cv2.LINE_AA)
    else:
        cv2.line(m, p0, p1, 255, 8, cv2.LINE_AA)
        q = (prog - 0.45) / 0.55
        pe = (int(p1[0] + (p2[0] - p1[0]) * q), int(p1[1] + (p2[1] - p1[1]) * q))
        cv2.line(m, p1, pe, 255, 8, cv2.LINE_AA)
    lay[..., :3] = np.array(col, np.float32) / 255.0
    lay[..., 3] = m / 255.0
    put(frame, lay, 0, 0, op)

def scene_overlay(f, k, t):
    lt = t - SC[k][0]
    L = TEXT_LEFT
    if k == 0:
        scrim = np.zeros((H, W), np.float32)
        cv2.ellipse(scrim, (480, 720), (600, 340), 0, 0, 360, 1.0, -1)
        scrim = cv2.GaussianBlur(scrim, (0, 0), 80) * 0.50
        f[:] = f * (1 - scrim[..., None])
        a = eo_expo(seg(lt, 0.10, 0.6))
        put_en_left(f, "Shipped on time,", EF(600, 60), WHITE, L, 500 + 30 * (1 - a), a)
        a2 = eo_expo(seg(lt, 0.6, 1.2))
        put_en_left(f, "but the bank is", EF(800, 92), WHITE, L, 590 + 36 * (1 - a2), a2)
        a3 = eo_expo(seg(lt, 1.0, 1.6))
        put_en_left(f, "holding your L/C", EF(800, 92), AMBER, L, 700 + 36 * (1 - a3), a3)
        a4 = eo_expo(seg(lt, 1.3, 1.9))
        put_en_left(f, "payment?", EF(800, 92), AMBER, L, 810 + 36 * (1 - a4), a4)
    elif k == 1:
        a = eo_expo(seg(lt, 0.05, 0.5))
        sheet(f, L, 500, 780, 330, a, COBALT, slide=50 * (1 - a))
        put_en_left(f, "UCP 600 · ARTICLE 14(a)", EF(700, 30), COBALT, L + 28, 548, a, shadow=0)
        a2 = eo_expo(seg(lt, 0.35, 0.85))
        put_en_left(f, "Banks examine the", EF(800, 64), NAVY, L + 40, 610, a2, shadow=0)
        a3 = eo_expo(seg(lt, 0.7, 1.2))
        put_en_left(f, "documents alone.", EF(800, 64), COBALT, L + 40, 690, a3, shadow=0)
    elif k == 2:
        a = eo_expo(seg(lt, 0.05, 0.5))
        sheet(f, L, 470, 780, 400, a, COBALT, slide=50 * (1 - a))
        put_en_left(f, "UCP 600 · ARTICLE 14(b)", EF(700, 30), COBALT, L + 28, 518, a, shadow=0)
        c = eo_cubic(seg(t, 7.95, 8.55))
        put_en_left(f, str(int(round(5 * c))), EF(800, 190), COBALT, L + 40, 560, a * (c > 0), shadow=0)
        a2 = eo_expo(seg(lt, 0.6, 1.1))
        put_en_left(f, "banking days", EF(800, 62), NAVY, L + 190, 600, a2, shadow=0)
        put_en_left(f, "maximum for each bank", EF(600, 40), SLATE, L + 190, 680, a2, shadow=0)
        a3 = eo_expo(seg(lt, 1.4, 1.9))
        put_en_left(f, "to decide if the presentation complies", EF(600, 38), NAVY, L + 40, 790, a3, shadow=0)
    elif k == 3:
        a = eo_expo(seg(lt, 0.05, 0.5))
        sheet(f, L, 450, 780, 470, a, AMBER, slide=50 * (1 - a))
        put_en_left(f, "UCP 600 · ARTICLE 14(c)", EF(700, 30), (196, 124, 20), L + 28, 498, a, shadow=0)
        c = eo_cubic(seg(t, 12.05, 12.70))
        put_en_left(f, str(int(round(21 * c))), EF(800, 180), (214, 132, 22), L + 40, 540, a * (c > 0), shadow=0)
        a2 = eo_expo(seg(lt, 0.5, 1.0))
        put_en_left(f, "calendar days", EF(800, 60), NAVY, L + 250, 575, a2, shadow=0)
        put_en_left(f, "after the shipment date", EF(600, 40), SLATE, L + 250, 655, a2, shadow=0)
        a3 = eo_expo(seg(lt, 1.2, 1.7))
        put_en_left(f, "for presentations with original", EF(600, 38), NAVY, L + 40, 770, a3, shadow=0)
        put_en_left(f, "transport documents", EF(600, 38), NAVY, L + 40, 818, a3, shadow=0)
        # VO "never after expiry" at 17.54
        a4 = eo_expo(seg(t, 17.45, 17.95))
        if a4 > 0:
            txt = "and never after the credit expires"
            wdt = int(en_w(txt, EF(700, 38))) + 56
            put(f, rrect(wdt, 70, 35, NAVY, 0.94), L + 40 * (1 - a4), 945, a4)
            put_en_left(f, txt, EF(700, 38), WHITE, L + 28 + 40 * (1 - a4), 958, a4, shadow=0)
    elif k == 4:
        a = eo_expo(seg(lt, 0.05, 0.5))
        sheet(f, L, 500, 780, 330, a, MINT, slide=50 * (1 - a))
        put_en_left(f, "UCP 600 · ARTICLE 14(d)", EF(700, 30), (30, 140, 108), L + 28, 548, a, shadow=0)
        a2 = eo_expo(seg(lt, 0.35, 0.85))
        put_en_left(f, "Data need not be identical,", EF(700, 52), NAVY, L + 40, 610, a2, shadow=0)
        a3 = eo_expo(seg(lt, 0.8, 1.3))
        put_en_left(f, "but must not conflict.", EF(800, 58), (24, 128, 98), L + 40, 690, a3, shadow=0)
    elif k == 5:
        a = eo_expo(seg(lt, 0.05, 0.5))
        sheet(f, L, 480, 780, 420, a, MINT, slide=50 * (1 - a))
        put_en_left(f, "BEFORE PRESENTATION", EF(700, 30), (30, 140, 108), L + 28, 528, a, shadow=0)
        items = ["Check every document", "against the credit", "Fix conflicts before you present"]
        for j, it in enumerate(items):
            aj = eo_expo(seg(lt, 0.4 + 0.45 * j, 0.85 + 0.45 * j))
            if aj <= 0: continue
            y = 600 + j * 92
            put(f, rrect(56, 56, 12, (232, 244, 239), 1.0), L + 40, y - 6, aj)
            tick(f, L + 68, y + 22, eo_cubic(seg(lt, 0.6 + 0.45 * j, 1.05 + 0.45 * j)), (30, 150, 112), 34, aj)
            put_en_left(f, it, EF(700, 46), NAVY, L + 120, y, aj, shadow=0)
    elif k == 6:
        f[:] = f * (1 - 0.28 * eo_cubic(seg(lt, 0.0, 0.6)))
        a = eo_expo(seg(lt, 0.1, 0.7))
        put_en_left(f, "Present clean", EF(800, 96), WHITE, L, 410, a)
        a2 = eo_expo(seg(lt, 0.35, 0.95))
        put_en_left(f, "documents.", EF(800, 96), AMBER, L, 530, a2)
        labels = [("Save", 0.8), ("Send to finance", 1.15), ("DM us", 1.5)]
        for j, (lb, t0) in enumerate(labels):
            aj = eo_expo(seg(lt, t0, t0 + 0.45))
            y = 700 + j * 105
            wdt = int(en_w(lb, EF(700, 42))) + 70
            put(f, rrect(wdt, 80, 40, AMBER if j != 2 else PAPER, 0.96), L + 40 * (aj - 1), y, aj)
            put_en_left(f, lb, EF(700, 42), NAVY, L + 35 + 40 * (aj - 1), y + 16, aj, shadow=0)
        a3 = eo_expo(seg(lt, 1.9, 2.5))
        put_en_left(f, "linkwinco.com", EF(800, 58), WHITE, L, 1040, a3)

SUBS = [
    (0.00, 3.65, ["Shipped on time, but the bank", "is holding your letter", "of credit payment?"]),
    (3.65, 7.65, ["Under a letter of credit, banks", "examine the documents alone."]),
    (7.65, 11.75, ["Each bank has up to five banking", "days to decide if they comply."]),
    (11.75, 19.20, ["With original transport documents,", "present within 21 calendar days", "after shipment,", "never after expiry."]),
    (19.20, 22.15, ["Document data must not conflict", "with the credit."]),
    (22.15, 26.20, ["Check every document against", "the credit before presentation."]),
    (26.20, 29.30, ["Save this and send it", "to your finance team."]),
]
def subtitles(f, t):
    for s, e, lines in SUBS:
        if s <= t < e:
            a = eo_cubic(seg(t, s, s + 0.22)) * (1 - seg(t, e - 0.15, e))
            font = EF(600, 39); lh = 58
            total = lh * len(lines); top = SUB_BOTTOM - total
            band = np.zeros((H, W), np.float32)
            widths = [en_w(ln, font) for ln in lines]
            cv2.rectangle(band, (TEXT_LEFT - 24, int(top - 22)), (int(TEXT_LEFT + max(widths) + 24), SUB_BOTTOM + 14), 1.0, -1)
            band = cv2.GaussianBlur(band, (0, 0), 22) * 0.48 * a
            f[:] = f * (1 - band[..., None])
            for j, ln in enumerate(lines):
                put_en_left(f, ln, font, WHITE, TEXT_LEFT, top + j * lh, a, shadow=0.8)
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
LX, LY = 88 - 4, 1478 - 4

def page_wipe(frame, t):
    for c in CUTS:
        if abs(t - c) <= 0.24:
            p = eio_quart(clamp((t - (c - 0.24)) / 0.48))
            x = -0.2 + p * 1.4
            xn = XX / W
            band = np.clip(1 - np.abs(xn - x) / 0.14, 0, 1) ** 1.5
            a = band * 0.7
            col = np.array((226, 236, 255), np.float32) / 255.0
            frame[:] = frame * (1 - a[..., None]) + col * a[..., None]
            return
XX = np.mgrid[0:H, 0:W][1].astype(np.float32)

def compose(t):
    k = scene_of(t)
    s, e, clip = SC[k]
    for j, sc in enumerate(SC):
        if abs(j - k) > 1 and sc[2].raw is not None and sc[2] is not clip: sc[2].free()
    f = grade_en(clip.frame(t - s))
    for c in CUTS:
        if c - 0.24 < t < c:
            kn = scene_of(c + 0.01); sn, en_, cn = SC[kn]
            g = grade_en(cn.frame(t - sn)); w = 0.5 * seg(t, c - 0.24, c)
            f = f * (1 - w) + g * w
        elif c <= t < c + 0.24 and k > 0 and abs(SC[k][0] - c) < 1e-6:
            sp, ep, cp = SC[k - 1]
            g = grade_en(cp.frame(t - sp)); w = 0.5 * (1 - seg(t, c, c + 0.24))
            f = f * (1 - w) + g * w
    scene_overlay(f, k, t)
    subtitles(f, t)
    lo = 0.66 * eo_cubic(clamp((t - 0.6) / 0.9))
    if lo > 0:
        put(f, LSH, LX - 12, LY - 12 + 2, lo)
        put(f, LMK, LX, LY, lo)
    f = f * eo_cubic(seg(t, 0.0, 0.35))
    f = f * (1 - 0.9 * seg(t, DUR - 0.5, DUR))
    page_wipe(f, t)
    return f

GR = [np.random.default_rng(i).normal(0, 0.010, (H, W)).astype(np.float32) for i in range(8)]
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
            Image.fromarray(render_frame(int(round(tt * FPS)))).save(f"/workspace/lw-1214/reelwork/prev/en_{tt:05.2f}.jpg", quality=92)
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-profile:v", "high", "-movflags", "+faststart", out],
                         stdin=subprocess.PIPE)
    for i in range(NF):
        p.stdin.write(render_frame(i).tobytes())
        if i % 60 == 0: print(i, NF, flush=True)
    p.stdin.close(); p.wait()
