"""LinkWin @linkwinco Persian Reel, 13 Dec 2026 — «ریسک روی عرشه»: FOB / CIF risk vs cost (Incoterms 2020).

ART DIRECTION: "Horizon Ledger" — full-bleed real aerial container-port footage (Pexels License, 4K) graded to a deep
  petrol/sea-glass tone; a luminous HORIZON LINE (risk line) is drawn across the frame on each scene and Persian
  "ledger" rows (seller / buyer) attach to it, so the moment risk passes is shown as a line the cargo crosses.
  Overlay cards are translucent petrol glass with a brass hairline; numerals/terms in Vazirmatn. Transitions are a
  soft diagonal light-band "horizon sweep" travelling bottom-left → top-right on phrase lines.
  Persian subtitles: Vazirmatn SemiBold, right-aligned within SAFE x 100–860, band y ≈ 1180–1400 (clear of top 220,
  bottom 320, right action rail ~x900–1080, and 4:5 feed crop y 285–1635; logo sits at y 1478).
  Ali 13 Dec 2026 correction: keep ALL text (overlays + subs) inside frame and clear of heart/comment icons
  in both the not-fully-open (4:5) and full-screen Reels views.
Palette: petrol #0B2A33, deep #061A20, ivory #F4EFE3, brass #D8B36A, sea-glass #8FD3C7, coral #F08A6C (risk on buyer).
Type: Vazirmatn (Black / ExtraBold / SemiBold / Medium).
Music: Michael Ramir C. "Turn This Up a Little Louder!" (pop, ~120 BPM, bar 2.0 s), Mixkit 1048, Mixkit Stock Music Free License.
  (Diego Nava "What About Action?" was dropped: its energy falls away after ~14 s.)
STATUS: Persian voiceover could NOT be generated (ElevenLabs quota exhausted: 16 credits left, 404 needed), so
  subtitles are timed to the planned narration beats only and the Reel is NOT PUBLISHABLE until the VO is added.
"""
import os, subprocess, sys, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = "/workspace/Linkwin-social"
OUT = os.path.join(ROOT, "posts", "2026-12-13", "reel")
A = os.path.join(OUT, "assets")
FOOT = "/workspace/lw-1213/reelwork"
W, H, FPS = 1080, 1920, 30
BAR = 2.0
DUR = 30.0   # extended from 26 s so the 29.1 s Persian VO (1.26x) fits within the 30 s limit
NF = int(round(DUR * FPS))
PETROL = (11, 42, 51); DEEP = (6, 26, 32); IVORY = (244, 239, 227); BRASS = (216, 179, 106)
GLASS = (143, 211, 199); CORAL = (240, 138, 108); MIST = (176, 200, 200)
VF = "/home/box/.local/share/fonts/vazirmatn/"

# Safe zones (Ali 13 Dec 2026 layout fix): stay inside 1080×1920 AND clear of IG chrome
# Full-screen: top 220, bottom 320, right action rail ~x 900–1080
# Not-fully-open / feed crop of 9:16 ≈ centered 4:5 → y 285–1635
TEXT_RIGHT = 880   # designed overlays (was 940; too close to action icons)
SUB_RIGHT = 860    # burned-in subtitles (extra margin under heart/comment)
TEXT_LEFT = 100
SUB_TOP_MAX = 1400 # subtitle block bottom edge (was 1430); keeps gap above logo at 1478

def F(name, sz): return ImageFont.truetype(VF + f"Vazirmatn-{name}.ttf", sz)
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def seg(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= a)
def eo_expo(x): return 1 - 2 ** (-10 * x) if x < 1 else 1.0
def eo_cubic(x): return 1 - (1 - x) ** 3
def eio_quart(x): return 8 * x ** 4 if x < .5 else 1 - (-2 * x + 2) ** 4 / 2

# ---------------- text rendering (RTL via raqm) ----------------
_tc = {}
def text_img(text, font, fill, alpha=255):
    key = (text, id(font), fill, alpha)
    if key in _tc: return _tc[key]
    asc, desc = font.getmetrics()
    w = int(math.ceil(font.getlength(text, direction="rtl", language="fa"))) + 24
    im = Image.new("RGBA", (w, asc + desc + 24), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.text((12, 12), text, font=font, fill=fill + (alpha,), direction="rtl", language="fa")
    bb = im.getbbox()
    arr = np.asarray(im).astype(np.float32) / 255.0
    _tc[key] = (arr, bb)
    return _tc[key]

def text_width(text, font):
    return font.getlength(text, direction="rtl", language="fa")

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

def put_text_right(frame, text, font, fill, right, top, op=1.0, shadow=0.55):
    """draw text so its right ink edge is at `right`, ink top at `top`."""
    arr, bb = text_img(text, font, fill)
    if bb is None: return 0
    x = right - bb[2]; y = top - bb[1]
    if shadow:
        a = arr[..., 3]
        sh = np.zeros_like(arr); sh[..., 3] = cv2.GaussianBlur(a, (0, 0), 7) * shadow
        put(frame, sh, x, y + 3, op)
    put(frame, arr, x, y, op)
    return bb[2] - bb[0]

def put_text_left(frame, text, font, fill, left, top, op=1.0, shadow=0.55):
    arr, bb = text_img(text, font, fill)
    if bb is None: return 0
    x = left - bb[0]; y = top - bb[1]
    if shadow:
        sh = np.zeros_like(arr); sh[..., 3] = cv2.GaussianBlur(arr[..., 3], (0, 0), 7) * shadow
        put(frame, sh, x, y + 3, op)
    put(frame, arr, x, y, op)
    return bb[2] - bb[0]

def rrect(w, h, r, fill, alpha=1.0, outline=None, ow=2):
    S = 2
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w * S - 1, h * S - 1], radius=r * S, fill=fill + (int(255 * alpha),),
                        outline=(outline + (255,)) if outline else None, width=ow * S if outline else 0)
    im = im.resize((w, h), Image.LANCZOS)
    return np.asarray(im).astype(np.float32) / 255.0

def rect(w, h, fill, alpha=1.0):
    a = np.zeros((h, w, 4), np.float32); a[..., :3] = np.array(fill, np.float32) / 255.0; a[..., 3] = alpha
    return a

# ---------------- footage ----------------
class Clip:
    def __init__(self, name, dur, cx0=0.5, cx1=0.5, z0=1.0, z1=1.05):
        self.name, self.dur, self.cx0, self.cx1, self.z0, self.z1 = name, dur, cx0, cx1, z0, z1
        self.raw = None
    def load(self):
        if self.raw is not None: return
        cmd = ["ffmpeg", "-v", "error", "-i", os.path.join(FOOT, self.name), "-t", str(self.dur + 0.3),
               "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
        raw = subprocess.run(cmd, stdout=subprocess.PIPE).stdout
        self.sw, self.sh = 3414, 1920
        self.n = len(raw) // (self.sw * self.sh * 3)
        self.raw = np.frombuffer(raw, np.uint8)[: self.n * self.sw * self.sh * 3].reshape(self.n, self.sh, self.sw, 3)
    def free(self): self.raw = None
    def frame(self, t):
        self.load()
        i = int(clamp(round(t * FPS), 0, self.n - 1))
        p = clamp(t / max(self.dur, 0.1))
        z = self.z0 + (self.z1 - self.z0) * p
        cx = self.cx0 + (self.cx1 - self.cx0) * p
        cw, ch = W / z, H / z
        x0 = clamp(cx * self.sw - cw / 2, 0, self.sw - cw)
        y0 = (self.sh - ch) / 2
        M = np.float32([[z, 0, -x0 * z], [0, z, -y0 * z]])
        out = cv2.warpAffine(self.raw[i], M, (W, H), flags=cv2.INTER_LINEAR)
        return out.astype(np.float32) / 255.0

def grade(f, dark=0.0):
    # petrol grade: cool shadows, slightly desaturated, contrast
    g = f.copy()
    lum = g @ np.array([0.299, 0.587, 0.114], np.float32)
    g = lum[..., None] * 0.28 + g * 0.72
    g = (g - 0.5) * 1.08 + 0.5
    sh = np.clip(1 - lum, 0, 1)[..., None]
    tint = np.array(PETROL, np.float32) / 255.0
    g = g * (1 - 0.22 * sh) + tint * 0.22 * sh
    # vertical density: darker top (for hook legibility) and darker lower third (subtitles)
    yy = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    top = np.clip((0.42 - yy) / 0.42, 0, 1) ** 1.4 * 0.45
    bot = np.clip((yy - 0.52) / 0.48, 0, 1) ** 1.3 * 0.62
    g = g * (1 - top - bot)
    if dark: g = g * (1 - dark)
    return np.clip(g, 0, 1)

# scenes: (start, end, clip)
SC = [
    (0.0, 4.0, Clip("px30262129-seg.mp4", 4.2, 0.55, 0.50, 1.00, 1.06)),
    (4.0, 8.0, Clip("px10391544-seg.mp4", 4.4, 0.48, 0.53, 1.05, 1.00)),
    (8.0, 12.0, Clip("px30523154-seg.mp4", 4.4, 0.52, 0.47, 1.00, 1.06)),
    (12.0, 16.0, Clip("px32747078-seg.mp4", 5.4, 0.50, 0.55, 1.04, 1.00)),
    (16.0, 20.0, Clip("px3840442-seg.mp4", 4.4, 0.46, 0.52, 1.00, 1.05)),
    (20.0, 30.0, Clip("px30262129-long.mp4", 10.0, 0.50, 0.50, 1.06, 1.00)),
]
CUTS = [4.0, 8.0, 12.0, 16.0, 20.0]   # on 2.0 s bar lines

def scene_of(t):
    for k, (s, e, c) in enumerate(SC):
        if s <= t < e: return k
    return len(SC) - 1

# ---------------- overlays ----------------
def horizon(frame, y, prog, col=BRASS, thick=3, glow=True, x0=88, x1=992):
    if prog <= 0: return
    xr = x1 - (x1 - x0) * eo_expo(prog)   # draws from right to left (RTL)
    if glow:
        g = np.zeros((H, W), np.float32)
        cv2.line(g, (int(xr), int(y)), (int(x1), int(y)), 1.0, thick + 10)
        g = cv2.GaussianBlur(g, (0, 0), 9) * 0.55
        frame[:] = frame * (1 - g[..., None]) + (np.array(col, np.float32) / 255.0) * g[..., None]
    lay = rect(int(x1 - xr) + 1, thick, col, 0.95)
    put(frame, lay, xr, y - thick / 2, 1.0)

def glass_card(frame, x, y, w, h, op=1.0, accent=BRASS):
    if op <= 0: return
    card = rrect(w, h, 18, DEEP, 0.70, outline=None)
    put(frame, card, x, y, op)
    put(frame, rect(w - 36, 2, accent, 0.9), x + 18, y, op)

def scene_overlay(f, k, t):
    lt = t - SC[k][0]
    if k == 0:
        # hook: soft scrim behind the headline so it stays legible over sun glare
        scrim = np.zeros((H, W), np.float32)
        cv2.ellipse(scrim, (560, 680), (560, 300), 0, 0, 360, 1.0, -1)
        scrim = cv2.GaussianBlur(scrim, (0, 0), 70) * 0.55
        f[:] = f * (1 - scrim[..., None])
        a = eo_expo(seg(lt, 0.15, 0.75))
        put_text_right(f, "قیمت CIF گرفته‌اید؟", F("SemiBold", 58), IVORY, TEXT_RIGHT, 470 + 30 * (1 - a), a)
        a2 = eo_expo(seg(lt, 0.9, 1.6))
        put_text_right(f, "ریسک تا مقصد", F("Black", 100), IVORY, TEXT_RIGHT, 560 + 40 * (1 - a2), a2)
        a3 = eo_expo(seg(lt, 1.4, 2.1))
        put_text_right(f, "با فروشنده است؟", F("Black", 100), BRASS, TEXT_RIGHT, 700 + 40 * (1 - a3), a3)
        horizon(f, 880, seg(lt, 2.0, 2.9), x0=TEXT_LEFT, x1=TEXT_RIGHT)
    elif k == 1:
        a = eo_expo(seg(lt, 0.1, 0.6))
        put_text_right(f, "نه.", F("Black", 140), CORAL, TEXT_RIGHT, 380, a)
        # two term plates
        for j, term in enumerate(["FOB", "CIF"]):
            aj = eo_expo(seg(lt, 0.5 + 0.25 * j, 1.1 + 0.25 * j))
            x = TEXT_RIGHT - 380 * (j + 1) - 20 * j + 50 * (1 - aj)
            glass_card(f, x, 560, 380, 170, aj)
            put_text_left(f, term, F("Black", 92), IVORY, x + 110, 585, aj)
        horizon(f, 800, seg(lt, 1.2, 2.0), x0=TEXT_LEFT, x1=TEXT_RIGHT)
        a4 = eo_expo(seg(lt, 1.8, 2.4))
        put_text_right(f, "ریسک وقتی منتقل می‌شود", F("SemiBold", 40), GLASS, TEXT_RIGHT, 820, a4)
        put_text_right(f, "که کالا روی کشتی قرار بگیرد", F("SemiBold", 40), GLASS, TEXT_RIGHT, 875, a4)
        a5 = eo_expo(seg(lt, 2.4, 3.0))
        put_text_right(f, "بندر بارگیری · اینکوترمز ۲۰۲۰", F("Medium", 34), MIST, TEXT_RIGHT, 940, a5)
    elif k == 2:
        a = eo_expo(seg(lt, 0.1, 0.6))
        put_text_right(f, "در CIF فروشنده می‌پردازد:", F("Bold", 56), IVORY, TEXT_RIGHT, 380, a)
        rows = [("کرایه حمل تا بندر مقصد", GLASS), ("بیمه بار تا بندر مقصد", GLASS)]
        for j, (txt, col) in enumerate(rows):
            aj = eo_expo(seg(lt, 0.5 + 0.35 * j, 1.1 + 0.35 * j))
            y = 470 + j * 120
            glass_card(f, 220 + 60 * (1 - aj), y, 640, 98, aj, accent=col)
            put_text_right(f, txt, F("SemiBold", 44), IVORY, TEXT_RIGHT - 20, y + 22, aj)
        a3 = eo_expo(seg(lt, 1.6, 2.2))
        horizon(f, 760, seg(lt, 1.5, 2.2), col=CORAL, x0=TEXT_LEFT, x1=TEXT_RIGHT)
        glass_card(f, 220, 800, 640, 110, a3, accent=CORAL)
        put_text_right(f, "اما ریسک دریا با شماست", F("ExtraBold", 54), CORAL, TEXT_RIGHT - 20, 822, a3)
    elif k == 3:
        a = eo_expo(seg(lt, 0.1, 0.6))
        put_text_right(f, "حداقل بیمه در CIF", F("Bold", 54), IVORY, TEXT_RIGHT, 380, a)
        # clause C vs clause A plates
        a1 = eo_expo(seg(lt, 0.5, 1.1))
        glass_card(f, 480 + 50 * (1 - a1), 470, 400, 280, a1, accent=BRASS)
        put_text_right(f, "کلوز C", F("Black", 78), BRASS, TEXT_RIGHT - 20, 500, a1)
        put_text_right(f, "پوشش محدود", F("SemiBold", 40), IVORY, TEXT_RIGHT - 20, 600, a1)
        put_text_right(f, "حداقل مقرر در CIF", F("Medium", 30), MIST, TEXT_RIGHT - 20, 660, a1)
        a2 = eo_expo(seg(lt, 1.9, 2.5))
        glass_card(f, 140 - 50 * (1 - a2), 470, 320, 280, a2, accent=GLASS)
        put_text_right(f, "کلوز A", F("Black", 78), GLASS, 430, 500, a2)
        put_text_right(f, "پوشش گسترده‌تر", F("SemiBold", 38), IVORY, 430, 600, a2)
        put_text_right(f, "با توافق در قرارداد", F("Medium", 30), MIST, 430, 660, a2)
        a3 = eo_expo(seg(lt, 3.0, 3.6))
        horizon(f, 810, seg(lt, 2.9, 3.6), x0=TEXT_LEFT, x1=TEXT_RIGHT)
        put_text_right(f, "پوشش بیشتر می‌خواهید؟", F("SemiBold", 40), IVORY, TEXT_RIGHT, 840, a3)
        put_text_right(f, "کلوز A را در قرارداد شرط کنید", F("SemiBold", 40), IVORY, TEXT_RIGHT, 895, a3)
    elif k == 4:
        a = eo_expo(seg(lt, 0.1, 0.6))
        put_text_right(f, "کالای کانتینری؟", F("Black", 92), IVORY, TEXT_RIGHT, 380, a)
        pairs = [("FOB", "FCA"), ("CIF", "CIP")]
        for j, (x_, y_) in enumerate(pairs):
            aj = eo_expo(seg(lt, 0.6 + 0.4 * j, 1.2 + 0.4 * j))
            y = 540 + j * 170
            glass_card(f, 140, y, 740, 140, aj)
            put_text_right(f, x_, F("Bold", 70), MIST, TEXT_RIGHT - 40, y + 30, aj)
            # drawn arrow pointing left (RTL reading: from old term on right to new)
            aa = eo_expo(seg(lt, 0.9 + 0.4 * j, 1.4 + 0.4 * j))
            if aa > 0:
                cy = int(y + 70); xr, xl = 620, 420 + int(60 * (1 - aa))
                col = tuple(int(c) for c in BRASS)
                lay = np.zeros((H, W, 4), np.float32)
                m = np.zeros((H, W), np.uint8)
                cv2.line(m, (xr, cy), (xl + 18, cy), 255, 7, cv2.LINE_AA)
                cv2.fillPoly(m, [np.array([[xl, cy], [xl + 34, cy - 24], [xl + 34, cy + 24]], np.int32)], 255, cv2.LINE_AA)
                lay[..., :3] = np.array(BRASS, np.float32) / 255.0
                lay[..., 3] = cv2.GaussianBlur(m, (0, 0), 0.6) / 255.0
                put(f, lay, 0, 0, aa)
            put_text_left(f, y_, F("Black", 80), GLASS, 190, y + 24, aa)
        a3 = eo_expo(seg(lt, 1.8, 2.4))
        horizon(f, 910, seg(lt, 1.7, 2.4), x0=TEXT_LEFT, x1=TEXT_RIGHT)
        put_text_right(f, "وقتی کالا در ترمینال", F("SemiBold", 40), IVORY, TEXT_RIGHT, 930, a3)
        put_text_right(f, "به شرکت حمل تحویل می‌شود", F("SemiBold", 40), IVORY, TEXT_RIGHT, 985, a3)
    elif k == 5:
        a = eo_expo(seg(lt, 0.1, 0.7))
        END_RIGHT = 820  # end-card CTA sits clear of the heart/comment rail
        put_text_right(f, "این نکته را", F("Black", 96), IVORY, END_RIGHT, 400, a)
        a2 = eo_expo(seg(lt, 0.4, 1.0))
        put_text_right(f, "ذخیره کنید", F("Black", 96), BRASS, END_RIGHT, 530, a2)
        labels = [("ذخیره", 1.0), ("ارسال برای همکار", 1.4), ("دایرکت", 1.8)]
        for j, (lb, t0) in enumerate(labels):
            aj = eo_expo(seg(lt, t0, t0 + 0.5))
            y = 700 + j * 105
            wdt = int(text_width(lb, F("Bold", 42))) + 70
            put(f, rrect(wdt, 80, 40, BRASS, 0.95), END_RIGHT - wdt + 40 * (1 - aj), y, aj)
            put_text_right(f, lb, F("Bold", 42), DEEP, END_RIGHT - 20 + 40 * (1 - aj), y + 14, aj, shadow=0)
        a3 = eo_expo(seg(lt, 2.3, 2.9))
        put_text_right(f, "linkwinco.com", F("ExtraBold", 58), IVORY, END_RIGHT, 1060, a3)

# subtitles: (start, end, [lines]) — re-synced to the ElevenLabs Behdad VO (1.26x tempo) using its word alignment
SUBS = [
    (0.00, 3.84, ["قیمت CIF گرفته‌اید؟", "فکر می‌کنید ریسک هم", "تا مقصد با فروشنده است؟"]),
    (3.85, 9.22, ["نه. در FOB و CIF، ریسک با قرار گرفتن", "کالا روی کشتی، به خریدار منتقل می‌شود."]),
    (9.23, 14.82, ["در CIF فروشنده کرایه و بیمه را", "تا بندر مقصد می‌پردازد؛", "اما ریسک دریا با شماست."]),
    (14.83, 21.59, ["حداقل بیمه CIF، کلوز C است؛", "پوششی محدود.", "پوشش بیشتر می‌خواهید؟", "کلوز A را در قرارداد شرط کنید."]),
    (21.60, 25.09, ["برای کانتینر، قواعد FCA و CIP مناسب‌ترند."]),
    # End-card already shows CTA + linkwinco.com — subtitle keeps the spoken line only (no URL duplicate)
    (25.10, 29.60, ["ذخیره کنید و برای همکارتان بفرستید."]),
]

def subtitles(f, t):
    for s, e, lines in SUBS:
        if s <= t < e:
            a = eo_cubic(seg(t, s, s + 0.25)) * (1 - seg(t, e - 0.18, e))
            font = F("SemiBold", 42)
            lh = 66
            total = lh * len(lines)
            top = SUB_TOP_MAX - total
            # soft backing band for legibility (inside safe left/right)
            band = np.zeros((H, W), np.float32)
            cv2.rectangle(band, (TEXT_LEFT - 20, int(top - 22)), (SUB_RIGHT + 20, SUB_TOP_MAX + 20), 1.0, -1)
            band = cv2.GaussianBlur(band, (0, 0), 22) * 0.42 * a
            f[:] = f * (1 - band[..., None])
            for j, ln in enumerate(lines):
                put_text_right(f, ln, font, IVORY, SUB_RIGHT, top + j * lh, a, shadow=0.8)
            return

# ---------------- logo ----------------
LOGO = Image.open(os.path.join(A, "logo-white.png")).convert("RGBA")
def logo_layers():
    a_ = LOGO.getchannel("A")
    sh = Image.new("RGBA", LOGO.size, (0, 0, 0, 0)); sh.putalpha(a_.point(lambda p: int(p * 0.55)))
    pad = Image.new("RGBA", (LOGO.size[0] + 24, LOGO.size[1] + 24), (0, 0, 0, 0)); pad.paste(sh, (12, 12))
    sh = pad.filter(ImageFilter.GaussianBlur(5))
    mk = Image.new("RGBA", LOGO.size, (246, 243, 236, 255)); mk.putalpha(a_)
    return np.asarray(sh).astype(np.float32) / 255.0, np.asarray(mk).astype(np.float32) / 255.0
LSH, LMK = logo_layers()

# ---------------- transition: diagonal horizon sweep ----------------
YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
DIAG = (XX / W) * 0.35 + (1 - YY / H) * 0.65   # 0 at bottom-left, 1 at top-right
def sweep(frame, t):
    for c in CUTS:
        if abs(t - c) <= 0.28:
            p = eio_quart(clamp((t - (c - 0.28)) / 0.56))
            lead = -0.15 + p * 1.3
            band = np.clip(1 - np.abs(DIAG - lead) / 0.16, 0, 1) ** 1.5
            col = np.array(BRASS, np.float32) / 255.0
            a = band * 0.85
            frame[:] = frame * (1 - a[..., None]) + col * a[..., None]
            # dark veil behind the band to hide the cut
            veil = np.clip((lead - DIAG) / 0.05, 0, 1) * np.clip((0.56 - p) / 0.12, 0, 1) * 0.0
            return

def compose(t):
    k = scene_of(t)
    s, e, clip = SC[k]
    for j, sc in enumerate(SC):
        if abs(j - k) > 1 and sc[2].raw is not None: sc[2].free()
    lt = t - s
    src_t = lt + (4.0 if k == 5 else 0.0)
    f = grade(clip.frame(src_t), 0.0 if k < 5 else 0.30 * eo_cubic(seg(lt, 0.0, 0.8)))
    scene_overlay(f, k, t)
    subtitles(f, t)
    lo = 0.66 * eo_cubic(clamp((t - 0.8) / 1.0))
    if lo > 0:
        put(f, LSH, 88 - 12, 1478 - 12 + 2, lo)
        put(f, LMK, 88, 1478, lo)
    # fade in/out
    f = f * eo_cubic(seg(t, 0.0, 0.4))
    f = f * (1 - 0.85 * seg(t, DUR - 0.6, DUR))
    sweep(f, t)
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
        for i in [int(x) for x in sys.argv[2].split(",")]:
            Image.fromarray(render_frame(i)).save(f"/workspace/lw-1213/reelwork/rf_{i:04d}.jpg", quality=92)
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-profile:v", "high", "-movflags", "+faststart", out],
                         stdin=subprocess.PIPE)
    for i in range(NF):
        p.stdin.write(render_frame(i).tobytes())
        if i % 60 == 0: print(i, NF, flush=True)
    p.stdin.close(); p.wait()
