"""LinkWin daily Reel, 11 Dec 2026 — "Dock Scale": chargeable weight (actual vs volumetric weight).

ART DIRECTION: "Dock Scale" — full-bleed live-action courier / parcel / apron footage (Mixkit, Free Stock Video
  License, Full HD) graded cool-navy, with bone "weighing-ticket" cards and Unbounded display type over it. A scale
  readout (Geist Mono, lime) counts up on the beat; numbers and formula are built live. Scene changes are a "slab wipe":
  a navy slab with a lime leading edge sweeps across on the bar line (7-sample motion blur), cut hidden under it.
  Not a footage band/window (9, 10 Dec), not plates, not object animation, not signage.
Palette: ink navy #0A1426, bone #F1EDE4, scale lime #CFF04A, slate #7C8AA0.
Type: Unbounded 700/800 (headlines, URL) + Geist Mono 500/700 (labels, readouts).
Music: Michael Ramir C. "A Night to Remember" (Mixkit Stock Music Free License), house, 110 BPM (beat 0.54547 s,
  bar 2.18188 s), from the bar at 10.677 s, 11 bars = 24.0 s.
Facts: volumetric (dimensional) weight air = L x W x H (cm) / 6,000 kg (IATA standard divisor; some express couriers use
  5,000). 60x50x40 = 120,000 cm3 / 6,000 = 20 kg. Sea LCL: typically 1 m3 = 1,000 kg (W/M), billed on the greater.
"""
import os, subprocess, sys, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "posts", "2026-12-11", "reel")
A = os.path.join(OUT, "assets")
FOOT = "/workspace/linkwin-2026-12-11/footage"
W, H, FPS = 1080, 1920, 30
BAR = 60 / 110.0 * 4
NB = 11
DUR = NB * BAR
NF = int(round(DUR * FPS))
INK = (10, 20, 38); BONE = (241, 237, 228); LIME = (207, 240, 74); SLATE = (124, 138, 160)
GF = "/usr/share/fonts/truetype/sand-box/google/"
def UB(sz, w=800):
    f = ImageFont.truetype(GF + "Unbounded/Unbounded-VariableFont_wght.ttf", sz); f.set_variation_by_axes([w]); return f
def GM(sz, w=500):
    f = ImageFont.truetype(GF + "Geist Mono/GeistMono-VariableFont_wght.ttf", sz); f.set_variation_by_axes([w]); return f

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def seg(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= a)
def eo_expo(x): return 1 - 2 ** (-10 * x) if x < 1 else 1.0
def eo_cubic(x): return 1 - (1 - x) ** 3
def eio_quart(x): return 8 * x ** 4 if x < .5 else 1 - (-2 * x + 2) ** 4 / 2
def eo_back(x, s=1.5): x -= 1; return 1 + (s + 1) * x ** 3 + s * x ** 2

# ---------- text layers (RGBA uint8, premultiplied later) ----------
_cache = {}
def tlayer(text, font, fill, pad=6, tracking=0):
    key = (text, id(font), fill, tracking)
    if key in _cache: return _cache[key]
    if tracking:
        w = sum(font.getlength(c) + tracking for c in text)
    else:
        w = font.getlength(text)
    asc, desc = font.getmetrics()
    im = Image.new("RGBA", (int(w) + pad * 2 + 2, asc + desc + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if tracking:
        x = pad
        for c in text:
            d.text((x, pad), c, font=font, fill=fill + (255,)); x += font.getlength(c) + tracking
    else:
        d.text((pad, pad), text, font=font, fill=fill + (255,))
    arr = np.asarray(im).astype(np.float32) / 255.0
    _cache[key] = arr
    return arr

def rrect(w, h, r, fill, alpha=1.0, outline=None):
    S = 2
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w * S - 1, h * S - 1], radius=r * S, fill=fill + (255,), outline=outline, width=2 * S if outline else 0)
    im = im.resize((w, h), Image.LANCZOS)
    arr = np.asarray(im).astype(np.float32) / 255.0
    arr[..., 3] *= alpha
    return arr

def put(frame, lay, x, y, op=1.0, clip=None):
    """alpha-composite float RGBA layer at sub-pixel (x, y) onto float RGB frame (0..1)."""
    if op <= 0: return
    h, w = lay.shape[:2]
    ix, iy = int(math.floor(x)), int(math.floor(y)); fx, fy = x - ix, y - iy
    if fx > 1e-3 or fy > 1e-3:
        M = np.float32([[1, 0, fx], [0, 1, fy]])
        pad = np.zeros((h + 2, w + 2, 4), np.float32); pad[:h, :w] = lay
        lay = cv2.warpAffine(pad, M, (w + 2, h + 2), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
        h, w = lay.shape[:2]
    x0, y0 = max(ix, 0), max(iy, 0); x1, y1 = min(ix + w, W), min(iy + h, H)
    if clip: y0 = max(y0, clip[0]); y1 = min(y1, clip[1])
    if x1 <= x0 or y1 <= y0: return
    sub = lay[y0 - iy:y1 - iy, x0 - ix:x1 - ix]
    a = sub[..., 3:4] * op
    frame[y0:y1, x0:x1] = frame[y0:y1, x0:x1] * (1 - a) + sub[..., :3] * a

def solid(w, h, col, a=1.0):
    arr = np.zeros((h, w, 4), np.float32); arr[..., :3] = np.array(col, np.float32) / 255.0; arr[..., 3] = a; return arr

def shadowed(lay, blur=14, strength=0.55, dy=4):
    a = lay[..., 3]
    s = cv2.GaussianBlur(a, (0, 0), blur) * strength
    out = np.zeros_like(lay); out[..., 3] = s
    return out

LOGO = Image.open(os.path.join(A, "logo-white.png")).convert("RGBA")
def logo_layers():
    a_ = LOGO.getchannel("A")
    sh = Image.new("RGBA", LOGO.size, (0, 0, 0, 0)); sh.putalpha(a_.point(lambda p: int(p * 0.55)))
    sh = sh.filter(__import__("PIL.ImageFilter", fromlist=["x"]).GaussianBlur(5))
    mk = Image.new("RGBA", LOGO.size, (246, 243, 236, 255)); mk.putalpha(a_)
    return np.asarray(sh).astype(np.float32) / 255.0, np.asarray(mk).astype(np.float32) / 255.0
LSH, LMK = logo_layers()

# ---------- footage ----------
class Clip:
    """decode a clip to 1080x1920 frames at 30 fps with pan/zoom; returns frame(t_local) float RGB."""
    def __init__(self, name, ss, dur, fx=0.5, fx2=None, z0=1.0, z1=1.06, vertical=False, fy=0.5):
        self.name, self.ss, self.dur = name, ss, dur
        self.fx, self.fx2, self.z0, self.z1, self.vertical, self.fy = fx, fx if fx2 is None else fx2, z0, z1, vertical, fy
        self.raw = None
    def load(self):
        if self.raw is not None: return
        if self.vertical:
            vf = "fps=30"; self.sw, self.sh = 1080, 1920
        else:
            vf = "fps=30,scale=-2:1920:flags=lanczos"; self.sh = 1920; self.sw = int(round(1920 * 1920 / 1080 / 2) * 2)
        cmd = ["ffmpeg", "-v", "error", "-ss", str(self.ss), "-i", os.path.join(FOOT, self.name + ".mp4"), "-t", str(self.dur + 0.2),
               "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
        raw = subprocess.run(cmd, stdout=subprocess.PIPE).stdout
        self.n = len(raw) // (self.sw * self.sh * 3)
        self.raw = np.frombuffer(raw, np.uint8)[: self.n * self.sw * self.sh * 3].reshape(self.n, self.sh, self.sw, 3)
    def free(self): self.raw = None
    def frame(self, t):
        self.load()
        i = min(int(t * FPS), self.n - 1)
        p = clamp(t / self.dur)
        z = self.z0 + (self.z1 - self.z0) * eo_cubic(p) if False else self.z0 + (self.z1 - self.z0) * p
        cw, ch = W / z * (self.sw / 1296.0 if False else 1.0), H / z
        # source window (in source px): scale so that z=1 shows ~ 1080x1920 of the 2304-high source / 1.2
        base = self.sh
        wh = base / z; ww = wh * W / H
        fx = self.fx + (self.fx2 - self.fx) * eio_quart(p) if False else self.fx + (self.fx2 - self.fx) * p
        cx = fx * self.sw; cy = self.fy * self.sh
        x0 = clamp(cx - ww / 2, 0, self.sw - ww); y0 = clamp(cy - wh / 2, 0, self.sh - wh)
        M = np.float32([[W / ww, 0, -x0 * W / ww], [0, H / wh, -y0 * H / wh]])
        out = cv2.warpAffine(self.raw[i], M, (W, H), flags=cv2.INTER_AREA if W / ww < 1 else cv2.INTER_CUBIC)
        return out.astype(np.float32) / 255.0

YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
VIGN = (1 - 0.30 * (((XX - W / 2) / (W / 2)) ** 2 + ((YY - H / 2) / (H / 2)) ** 2) / 2)[..., None]
TOPSCRIM = np.clip(1 - YY / 900.0, 0, 1)[..., None] ** 1.6 * 0.60
BOTSCRIM = np.clip((YY - 1000) / 900.0, 0, 1)[..., None] ** 1.3 * 0.62
NAVY = np.array(INK, np.float32) / 255.0
def grade(f, extra_dark=0.0):
    g = f.mean(axis=2, keepdims=True)
    f = g + (f - g) * 0.80                      # desaturate
    f = (f - 0.5) * 1.07 + 0.5
    f = f * np.array([0.95, 1.0, 1.06], np.float32)  # cool
    f = f * VIGN
    sc = np.clip(TOPSCRIM + BOTSCRIM + extra_dark, 0, 0.85)
    f = f * (1 - sc) + NAVY * sc
    return np.clip(f, 0, 1)

rng = np.random.default_rng(11)
GRAIN = [(rng.standard_normal((H // 2, W // 2)).astype(np.float32) * 0.014) for _ in range(6)]
def grain(f, i):
    g = cv2.resize(GRAIN[i % 6], (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
    return f + g

# ---------- scenes ----------
B = BAR
SC = [  # (start bar, end bar, clip)
    (0, 1, Clip("42137", 0.4, B * 1 + 0.4, vertical=True, fx=.5, fy=.5, z0=1.04, z1=1.0)),
    (1, 3, Clip("31267", 7.3, B * 2 + 0.4, fx=.46, fx2=.70, fy=.5, z0=1.0, z1=1.03)),
    (3, 5, Clip("31346", 3.0, B * 2 + 0.4, fx=.32, fx2=.57, fy=.5, z0=1.0, z1=1.03)),
    (5, 7, Clip("4003", 4.0, B * 2 + 0.4, fx=.50, fx2=.55, fy=.5, z0=1.0, z1=1.05)),
    (7, 9, Clip("31998", 0.2, B * 2 + 0.4, fx=.60, fx2=.55, fy=.5, z0=1.0, z1=1.06)),
    (9, 10, Clip("31346", 0.2, B * 1 + 0.4, fx=.43, fx2=.45, fy=.5, z0=1.0, z1=1.03)),
    (10, 11, Clip("42137", 6.0, B * 1 + 0.4, vertical=True, fx=.5, fy=.5, z0=1.0, z1=1.05)),
]
def scene_of(t):
    for k, (a, b, c) in enumerate(SC):
        if a * B <= t < b * B: return k
    return len(SC) - 1

L = lambda s, f, c, **k: tlayer(s, f, c, **k)
TX = 88
F_LAB = GM(30, 700); F_H = UB(66, 800); F_H2 = UB(58, 700); F_HUGE = UB(112, 800); F_NUM = GM(150, 700); F_MID = GM(40, 500)

def rise(frame, lay, x, y, t, t0, dur=0.7, dist=64, clipbox=None, shadow=True):
    p = eo_expo(clamp((t - t0) / dur))
    if p <= 0: return
    yy = y + (1 - p) * dist
    clip = (int(y - 8), int(y + lay.shape[0] + 8)) if clipbox is None else clipbox
    if shadow: put(frame, shadowed(lay, 18, .5), x, yy + 4, 1.0, clip)
    put(frame, lay, x, yy, 1.0, clip)

def label(frame, text, t, t0, y=282, col=LIME):
    p = eo_cubic(clamp((t - t0) / 0.5))
    lay = L(text, F_LAB, col, tracking=4)
    put(frame, shadowed(lay, 8, .6), TX - 18 * (1 - p), y + 2, p)
    put(frame, lay, TX - 18 * (1 - p), y, p)

def scene_overlay(frame, k, t, lt):
    """t = global time, lt = time since scene start."""
    if k == 0:
        rise(frame, L("Light box.", F_HUGE, BONE), TX, 380, t, 0.12, .75, 90)
        rise(frame, L("Heavy bill.", F_HUGE, LIME), TX, 520, t, 0.55, .75, 90)
    elif k == 1:
        label(frame, "CHARGEABLE WEIGHT", t, SC[1][0] * B + 0.1)
        s0 = SC[1][0] * B
        for i, s in enumerate(["You pay for", "the greater of", "two weights."]):
            rise(frame, L(s, F_H, BONE), TX, 340 + i * 88, t, s0 + 0.20 + i * 0.16, .8, 70)
    elif k == 2:
        s0 = SC[2][0] * B
        label(frame, "ONE PARCEL, TWO NUMBERS", t, s0 + 0.1)
        rise(frame, L("Light on the scale.", F_H2, BONE), TX, 340, t, s0 + 0.2, .8, 70)
        rise(frame, L("Big in space.", F_H2, BONE), TX, 420, t, s0 + 0.36, .8, 70)
        # tickets
        for j, (nm, val, tt0) in enumerate([("ACTUAL WEIGHT", 8, 0.55), ("VOLUME WEIGHT", 20, 1.25)]):
            y = 880 + j * 190
            p = eo_expo(clamp((t - s0 - tt0) / 0.7))
            if p <= 0: continue
            x = 72 - (1 - p) * 700
            put(frame, shadowed(rrect(800, 168, 26, BONE), 22, .5), x, y + 8, 1)
            put(frame, rrect(800, 168, 26, BONE), x, y, 1)
            put(frame, L(nm, GM(28, 700), (60, 72, 92), tracking=3), x + 40, y + 34, 1)
            cnt = eo_cubic(clamp((t - s0 - tt0 - 0.35) / 0.6))
            n = int(round(val * cnt))
            put(frame, L(f"{n} kg", GM(76, 700), INK), x + 40, y + 70, 1)
            # bar of fill
            bw = int(300 * (val / 20.0) * cnt)
            if bw > 0: put(frame, solid(bw, 14, LIME if j == 1 else SLATE), x + 440, y + 100, 1)
        pb = eo_back(clamp((t - s0 - 2.45) / 0.45))
        if pb > 0:
            sw = int(800 * clamp(pb, 0, 1.0)) if pb <= 1 else 800
            put(frame, solid(max(sw, 1), 96, LIME), 72, 1270, 1)
            if pb > 0.5: put(frame, L("BILLED: 20 kg", GM(46, 700), INK), 108, 1296, clamp((pb - .5) * 3))
    elif k == 3:
        s0 = SC[3][0] * B
        label(frame, "AIR FREIGHT", t, s0 + 0.1)
        rise(frame, L("Volume weight", F_H, BONE), TX, 340, t, s0 + 0.2, .8, 70)
        p = eo_expo(clamp((t - s0 - 0.5) / 0.7))
        y = 800
        if p > 0:
            x = 72 - (1 - p) * 700
            put(frame, shadowed(rrect(900, 500, 28, BONE), 24, .5), x, y + 8, 1)
            put(frame, rrect(900, 500, 28, BONE), x, y, 1)
            put(frame, L("L × W × H (cm) ÷ 6,000", GM(46, 700), INK), x + 40, y + 36, 1)
            put(frame, solid(820, 3, (190, 186, 176)), x + 40, y + 112, 1)
            rows = [("60 × 50 × 40 cm", 0.95), ("= 120,000 cm³", 1.45), ("÷ 6,000", 1.95)]
            for i, (s, tt) in enumerate(rows):
                pr = eo_cubic(clamp((t - s0 - tt) / 0.4))
                put(frame, L(s, GM(52, 500), (60, 72, 92)), x + 40, y + 140 + i * 74 + (1 - pr) * 20, pr)
            pr = eo_back(clamp((t - s0 - 2.45) / 0.5))
            if pr > 0:
                put(frame, solid(int(820 * clamp(pr, 0, 1)), 96, INK), x + 40, y + 372, 1)
                put(frame, L("= 20 kg billed", GM(52, 700), LIME), x + 72, y + 392, clamp((pr - .4) * 2))
        pn = eo_cubic(clamp((t - s0 - 3.2) / 0.5))
        put(frame, shadowed(L("Standard divisor 6,000. Some couriers use 5,000.", GM(27, 500), BONE), 8, .7), TX, 1352, pn)
        put(frame, L("Standard divisor 6,000. Some couriers use 5,000.", GM(27, 500), BONE), TX, 1350, pn)
    elif k == 4:
        s0 = SC[4][0] * B
        label(frame, "SEA · LCL", t, s0 + 0.1)
        rise(frame, L("Usually 1 m³", F_H, BONE), TX, 340, t, s0 + 0.2, .8, 70)
        rise(frame, L("= 1,000 kg.", F_H, LIME), TX, 428, t, s0 + 0.36, .8, 70)
        p = eo_expo(clamp((t - s0 - 1.1) / 0.7))
        y = 940
        if p > 0:
            x = 72 - (1 - p) * 700
            put(frame, shadowed(rrect(860, 270, 28, BONE), 24, .5), x, y + 8, 1)
            put(frame, rrect(860, 270, 28, BONE), x, y, 1)
            put(frame, L("W / M", GM(34, 700), (60, 72, 92), tracking=4), x + 40, y + 34, 1)
            put(frame, L("Billed on the greater:", GM(44, 500), INK), x + 40, y + 94, 1)
            put(frame, L("weight or volume.", GM(44, 700), INK), x + 40, y + 154, 1)
    elif k == 5:
        s0 = SC[5][0] * B
        label(frame, "TIP", t, s0 + 0.1)
        for i, s in enumerate(["Pack tighter.", "Ask your forwarder", "for the divisor."]):
            rise(frame, L(s, F_H2, BONE if i < 2 else LIME), TX, 340 + i * 80, t, s0 + 0.2 + i * 0.17, .8, 70)
    elif k == 6:
        s0 = SC[6][0] * B
        p = eo_expo(clamp((t - s0 - 0.1) / 0.8))
        # end plate: navy card, bone text
        ex = 72
        put(frame, solid(W, H, INK, 0.62 * eo_cubic(clamp((t - s0) / 0.5))), 0, 0, 1)
        rise(frame, L("Ship it right.", F_H2, BONE), TX, 620, t, s0 + 0.15, .8, 70)
        rise(frame, L("linkwinco.com", UB(78, 800), LIME), TX, 720, t, s0 + 0.35, .8, 70)
        pl = eo_cubic(clamp((t - s0 - 0.8) / 0.6))
        put(frame, solid(int(300 * pl), 4, LIME), TX, 850, 1)

WS = W + 300
def wipe(frame, t):
    """slab wipe at each scene change: navy slab (lime leading/trailing edge) sweeps right->left; analytic motion blur."""
    for b in (1, 3, 5, 7, 9, 10):
        c = b * B
        if abs(t - c) <= 0.26:
            n = 24
            acc = np.zeros((W, 4), np.float32)
            for s_ in range(n):
                ts = t + (s_ / (n - 1) - 0.5) * (1.0 / FPS) * 0.9
                p = eio_quart(clamp((ts - (c - 0.24)) / 0.48))
                xl = W - p * (W + WS)
                col = np.zeros((W, 4), np.float32)
                xs = np.arange(W, dtype=np.float32)
                cov = np.clip(np.minimum(xs + 1 - xl, xl + WS - xs), 0, 1)       # slab body coverage
                led = np.clip(np.minimum(xs + 1 - (xl - 12), xl - xs), 0, 1)     # lime leading edge
                trl = np.clip(np.minimum(xs + 1 - (xl + WS), xl + WS + 12 - xs), 0, 1)
                navy = np.array(INK, np.float32) / 255.0; lime = np.array(LIME, np.float32) / 255.0
                a = np.clip(cov + led + trl, 0, 1)
                rgb = (navy[None] * cov[:, None] + lime[None] * (led + trl)[:, None]) / np.maximum(cov + led + trl, 1e-6)[:, None]
                col[:, :3] = rgb; col[:, 3] = a
                acc += col
            acc /= n
            # premultiplied accumulate: recompute rgb weighted by alpha
            frame[:] = frame * (1 - acc[None, :, 3:4]) + acc[None, :, :3] * 1.0 * (acc[None, :, 3:4] > 0) * acc[None, :, 3:4]
            return

def compose(t):
    k = scene_of(t)
    # during the first half of a slab wipe, the previous scene is shown, after centre the next scene
    clip = SC[k][2]
    for j, sc in enumerate(SC):
        if abs(j - k) > 1 and sc[2].raw is not None: sc[2].free()
    lt = t - SC[k][0] * B
    f = grade(clip.frame(clamp(lt, 0, clip.dur)), 0.0 if k < 6 else 0.0)
    scene_overlay(f, k, t, lt)
    # logo lower-left, 66 % (1 Dec grid)
    lo = 0.66 * eo_cubic(clamp((t - 1.0) / 1.0))
    if lo > 0:
        put(f, LSH, 88 - 12, 1478 - 12 + 2, lo * 1.0)
        put(f, LMK, 88, 1478, lo)
    return f

def render_frame(i):
    t = i / FPS
    f = compose(t)
    wipe(f, t)
    return np.clip(grain(f, i) * 255 + 0.5, 0, 255).astype(np.uint8)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(OUT, "video-silent.mp4")
    only = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 and not sys.argv[2].startswith("range") else None
    if len(sys.argv) > 3 and sys.argv[2] == "range":
        a, b = int(sys.argv[3]), int(sys.argv[4])
        with open(out, "wb") as fh:
            for i in range(a, b): fh.write(render_frame(i).tobytes())
        sys.exit()
    if only:
        for i in only:
            Image.fromarray(render_frame(i)).save(f"/tmp/rf_{i:04d}.jpg", quality=92)
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "slow", "-crf", "14", "-pix_fmt", "yuv420p", "-profile:v", "high", "-movflags", "+faststart", out],
                         stdin=subprocess.PIPE)
    for i in range(NF):
        p.stdin.write(render_frame(i).tobytes())
        if i % 60 == 0: print(i, NF, flush=True)
    p.stdin.close(); p.wait()
