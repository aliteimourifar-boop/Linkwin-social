"""LinkWin daily Reel, 12 Dec 2026 — "Sample Pull": AQL sampling, how an inspector decides on a 5,000-piece lot.

ART DIRECTION "Sample Pull" (documentary focus-pull): full-bleed real garment-factory footage (Pexels, Mixkit) in a warm
  filmic grade (lifted umber shadows, warm highlights, soft halation, fine grain). Type is CENTRED in the middle of the
  frame like a documentary title card: Instrument Serif (regular + italic) statements in ivory, Instrument Sans tracked
  labels flanked by hairlines. Everything moves through FOCUS: words resolve from blur word-by-word; scenes change with a
  rack-focus pull (outgoing clip blurs and breathes forward, incoming clip resolves) landing on the downbeat. The data
  moment is a hand-drawn tally (gate-of-five strokes) written stroke by stroke on the beat to 10 (accept) and 11 (reject).
  Not slab wipes (11 Dec), not camera travel down a page (10 Dec), not a footage window on a page (9 Dec), not object
  animation (7 Dec), not a tabletop (6 Dec); no Unbounded/Syne/DM Serif/Tektur/Newsreader/Barlow.
Palette: umber black #14100C, ivory #F7F1E3, chalk-sky label #BFD6EA, accept sage #A6E3B8, reject coral #FF8C78.
Music: Eugenio Mininni "Adone" (funk, ~114.8 BPM), Mixkit Stock Music Free License, https://assets.mixkit.co/music/635/635.mp3,
  from the downbeat at ~9.03 s, 12 bars = ~25.08 s, 1.6 s fade-out.
Footage: Pexels License — Romit Majumdar 15459706; EqualStock IN 31360109; Tima Miroshnichenko 6766759;
  Usman AbdulrasheedGambo 32243773, 32243782. Mixkit Stock Video Free License — 4705 "Young worker doing inventory".
Facts (fetched 12 Dec 2026): ISO 2859-1 / ANSI/ASQ Z1.4 general inspection level II, single sampling, normal inspection:
  lot 3,201-10,000 -> code letter L -> sample 200; AQL 2.5 accept 10 / reject 11; AQL 4.0 accept 14 / reject 15
  (QIMA AQL page; cleartoload AQL charts PDF; aqlchart.com Table II-A).
"""
import os, subprocess, sys, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "posts", "2026-12-12", "reel")
A = os.path.join(OUT, "assets")
FOOT = "/workspace/linkwin-2026-12-12/footage"
W, H, FPS = 1080, 1920, 30
BEAT = float(os.environ.get("BEAT", "0.52263"))
BAR = BEAT * 4
NB = 12
DUR = NB * BAR
NF = int(round(DUR * FPS))
IVORY = (247, 241, 227); SKY = (191, 214, 234); SAGE = (166, 227, 184); CORAL = (255, 140, 120); UMBER = (20, 16, 12)
GF = "/usr/share/fonts/truetype/sand-box/google/"
def SERIF(sz, it=False): return ImageFont.truetype(GF + ("Instrument Serif/InstrumentSerif-Italic.ttf" if it else "Instrument Serif/InstrumentSerif-Regular.ttf"), sz)
def SANS(sz, w=600):
    f = ImageFont.truetype(GF + "Instrument Sans/InstrumentSans-VariableFont_wdth,wght.ttf", sz)
    try: f.set_variation_by_axes([100, w])
    except Exception: pass
    return f

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo_expo(x): return 1 - 2 ** (-10 * x) if x < 1 else 1.0
def eo_cubic(x): return 1 - (1 - x) ** 3
def eio_sine(x): return -(math.cos(math.pi * x) - 1) / 2
def eio_cubic(x): return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2

# ---------- layers ----------
def to_arr(im): return np.asarray(im).astype(np.float32) / 255.0
_tc = {}
def text_im(text, font, fill, tracking=0, pad=24):
    key = (text, id(font), fill, tracking)
    if key in _tc: return _tc[key]
    w = sum(font.getlength(c) + tracking for c in text) - tracking if tracking else font.getlength(text)
    asc, desc = font.getmetrics()
    im = Image.new("RGBA", (int(math.ceil(w)) + pad * 2, asc + desc + pad * 2), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if tracking:
        x = pad
        for c in text: d.text((x, pad), c, font=font, fill=fill + (255,)); x += font.getlength(c) + tracking
    else:
        d.text((pad, pad), text, font=font, fill=fill + (255,))
    _tc[key] = im
    return im

def put(frame, lay, x, y, op=1.0):
    if op <= 0.002: return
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

_bc = {}
def blurred(im, r):
    """premultiplied-safe blur of an RGBA PIL image, radius quantised to 0.5 px; returns float RGBA array."""
    r = round(r * 2) / 2
    key = (id(im), r)
    if key in _bc: return _bc[key]
    a = to_arr(im)
    if r > 0.25:
        pm = a.copy(); pm[..., :3] *= pm[..., 3:4]
        pm = cv2.GaussianBlur(pm, (0, 0), r)
        al = np.maximum(pm[..., 3:4], 1e-6)
        a = np.concatenate([np.where(pm[..., 3:4] > 1e-6, pm[..., :3] / al, 0), pm[..., 3:4]], axis=2)
    if len(_bc) > 1500: _bc.clear()
    _bc[key] = a
    return a

def shadow_of(im, r=16, k=0.55):
    key = ("sh", id(im), r, k)
    if key in _bc: return _bc[key]
    a = to_arr(im); s = np.zeros_like(a); s[..., 3] = cv2.GaussianBlur(a[..., 3], (0, 0), r) * k
    _bc[key] = s
    return s

def focus_in(frame, im, cx, y, t, t0, dur=0.55, out_t=None, out_dur=0.35, shadow=True, align="c", x=None):
    """word/line resolves from blur: blur 14->0, opacity 0->1, rise 22->0. Optional exit by focus-out."""
    p = clamp((t - t0) / dur)
    if p <= 0: return
    e = eo_cubic(p)
    q = 0.0
    if out_t is not None: q = eio_sine(clamp((t - out_t) / out_dur))
    op = e * (1 - q)
    if op <= 0.002: return
    r = 14 * (1 - e) + 10 * q
    dy = 22 * (1 - e) - 14 * q
    w = im.size[0]
    xx = cx - w / 2 if align == "c" else x
    if shadow: put(frame, shadow_of(im), xx, y + dy + 5, op * 0.9)
    put(frame, blurred(im, r), xx, y + dy, op)

def words_in(frame, words_ims, cx, y, t, t0, stagger=0.07, **kw):
    gap = 0
    total = sum(im.size[0] for im in words_ims) - 48 * (len(words_ims) - 1) + 0
    x = cx - total / 2
    for i, im in enumerate(words_ims):
        focus_in(frame, im, None, y, t, t0 + i * stagger, align="l", x=x, **kw)
        x += im.size[0] - 48 + 0

def line_words(text, font, fill):
    ws = text.split(" ")
    sp = font.getlength(" ")
    return [text_im(w + ("" if i == len(ws) - 1 else ""), font, fill) for i, w in enumerate(ws)], sp

def statement(frame, text, font, fill, cy, t, t0, out_t=None, stagger=0.075):
    ims, sp = line_words(text, font, fill)
    pad = 24
    total = sum(im.size[0] - 2 * pad for im in ims) + sp * (len(ims) - 1)
    x = W / 2 - total / 2 - pad
    for i, im in enumerate(ims):
        focus_in(frame, im, None, cy, t, t0 + i * stagger, align="l", x=x, out_t=out_t)
        x += im.size[0] - 2 * pad + sp

F_LAB = SANS(27, 620); F_BIG = SERIF(132); F_BIGI = SERIF(132, True); F_MID = SERIF(96); F_MIDI = SERIF(96, True)
F_SMALL = SANS(30, 500); F_URL = SANS(46, 600); F_END = SERIF(118); F_ENDI = SERIF(118, True)

def label(frame, text, cy, t, t0, out_t=None, col=SKY):
    im = text_im(text, F_LAB, col, tracking=6)
    focus_in(frame, im, W / 2, cy, t, t0, dur=0.5, out_t=out_t, shadow=True)
    # hairlines grow outward from the label
    p = eo_expo(clamp((t - t0 - 0.1) / 0.7)); q = 0 if out_t is None else eio_sine(clamp((t - out_t) / 0.35))
    if p > 0 and q < 1:
        half = (im.size[0] - 48) / 2; L = 70 * p
        yy = int(cy + im.size[1] / 2) - 1
        a = (1 - q) * 0.75
        for sgn in (-1, 1):
            xa = W / 2 + sgn * (half + 22); xb = xa + sgn * L
            x0, x1 = int(min(xa, xb)), int(max(xa, xb))
            if x1 > x0:
                frame[yy:yy + 2, x0:x1] = frame[yy:yy + 2, x0:x1] * (1 - a) + np.array(col, np.float32) / 255 * a

# ---------- tally (gate of five) ----------
def tally_layer(n_strokes_progress, col, scale=1.0):
    """returns RGBA array of tally strokes; n_strokes_progress e.g. 7.4 = 7 full strokes + 40% of 8th."""
    S = 3
    gw, gh, gap = 190, 190, 80
    groups = 3
    Wd = int((groups * gw + (groups - 1) * gap + 40) * S); Hd = int((gh + 40) * S)
    im = Image.new("RGBA", (Wd, Hd), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    k = 0
    for g in range(groups):
        ox = (20 + g * (gw + gap)) * S; oy = 20 * S
        strokes = [((ox + (24 + i * 44) * S, oy + 6 * S), (ox + (18 + i * 44) * S, oy + (gh - 6) * S)) for i in range(4)]
        strokes.append(((ox - 6 * S, oy + (gh - 30) * S), (ox + (gw + 2) * S, oy + 26 * S)))
        for (a, b) in strokes:
            pr = clamp(n_strokes_progress - k)
            if pr > 0:
                e = eo_cubic(pr)
                bx = a[0] + (b[0] - a[0]) * e; by = a[1] + (b[1] - a[1]) * e
                wdt = int(13 * S)
                d.line([a, (bx, by)], fill=col + (255,), width=wdt)
                r = wdt / 2
                d.ellipse([a[0] - r, a[1] - r, a[0] + r, a[1] + r], fill=col + (255,))
                d.ellipse([bx - r, by - r, bx + r, by + r], fill=col + (255,))
            k += 1
    im = im.resize((Wd // S, Hd // S), Image.LANCZOS)
    return im

# ---------- footage (streamed) ----------
class Clip:
    def __init__(self, name, ss, dur, x0=0.5, x1=0.5, z0=1.0, z1=1.05):
        self.name, self.ss, self.dur, self.x0, self.x1, self.z0, self.z1 = name, ss, dur, x0, x1, z0, z1
        self.p = None; self.idx = -1; self.cur = None
        info = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height",
                               "-of", "csv=p=0", os.path.join(FOOT, name)], capture_output=True, text=True).stdout.strip().split(",")
        sw, sh = int(info[0]), int(info[1])
        self.HH = 2016; self.WW = int(round(sw * self.HH / sh / 2) * 2)
    def start(self):
        cmd = ["ffmpeg", "-v", "error", "-ss", str(self.ss), "-i", os.path.join(FOOT, self.name), "-t", str(self.dur + 0.5),
               "-vf", f"fps=30,scale={self.WW}:{self.HH}:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
        self.p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, bufsize=10 ** 8)
    def read_to(self, i):
        if self.p is None: self.start()
        n = self.WW * self.HH * 3
        while self.idx < i:
            b = self.p.stdout.read(n)
            if len(b) < n: break
            self.cur = np.frombuffer(b, np.uint8).reshape(self.HH, self.WW, 3); self.idx += 1
        return self.cur
    def close(self):
        if self.p: self.p.kill(); self.p = None
    def frame(self, lt):
        i = max(0, int(round(lt * FPS)))
        src = self.read_to(i)
        p = clamp(lt / self.dur)
        e = eio_sine(p)
        z = self.z0 + (self.z1 - self.z0) * e
        fx = self.x0 + (self.x1 - self.x0) * e
        wh = 1920 / z * (self.HH / 2016) * (2016 / 1920) * (1920 / 2016)  # visible source height
        wh = self.HH / (z * 1.05)
        ww = wh * W / H
        cx = fx * self.WW; cy = self.HH / 2
        xa = clamp(cx - ww / 2, 0, self.WW - ww); ya = clamp(cy - wh / 2, 0, self.HH - wh)
        M = np.float32([[W / ww, 0, -xa * W / ww], [0, H / wh, -ya * H / wh]])
        out = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_LINEAR)
        return out.astype(np.float32) / 255.0

YY, XX = np.mgrid[0:H, 0:W].astype(np.float32)
VIGN = (1 - 0.42 * (((XX - W / 2) / (W * 0.62)) ** 2 + ((YY - H * 0.48) / (H * 0.62)) ** 2))[..., None].clip(0.35, 1)
CENTRE = np.exp(-(((YY - 960) / 470) ** 2))[..., None]          # soft darkening band behind centred type
UMB = np.array(UMBER, np.float32) / 255
def grade(f, centre=0.42, extra=0.0):
    lum = f @ np.array([0.2126, 0.7152, 0.0722], np.float32)
    f = lum[..., None] + (f - lum[..., None]) * 0.86
    # warm highlights / umber shadows split-tone
    f = f + (np.array([0.035, 0.012, -0.03], np.float32) * lum[..., None]) + np.array([0.018, 0.010, 0.004], np.float32) * (1 - lum[..., None])
    f = np.clip((f - 0.5) * 1.06 + 0.5, 0, 1)
    # halation: blurred highlights added back warm
    hi = np.clip(lum - 0.72, 0, 1)
    hal = cv2.GaussianBlur(cv2.resize(hi, (W // 4, H // 4)), (0, 0), 6)
    hal = cv2.resize(hal, (W, H))[..., None]
    f = f + hal * np.array([0.30, 0.16, 0.08], np.float32)
    f = f * VIGN
    a = np.clip(CENTRE * centre + extra, 0, 0.92)
    f = f * (1 - a) + UMB * a
    return np.clip(f, 0, 1)

rng = np.random.default_rng(1212)
GR = [rng.standard_normal((H // 2, W // 2)).astype(np.float32) * 0.012 for _ in range(8)]
def grain(f, i): return f + cv2.resize(GR[i % 8], (W, H))[..., None]

def defocus(f, r, z=1.0):
    if z != 1.0:
        M = cv2.getRotationMatrix2D((W / 2, H / 2), 0, z); f = cv2.warpAffine(f, M, (W, H), borderMode=cv2.BORDER_REFLECT)
    if r > 0.3:
        s = 4 if r > 6 else 2
        sm = cv2.resize(f, (W // s, H // s), interpolation=cv2.INTER_AREA)
        sm = cv2.GaussianBlur(sm, (0, 0), r / s)
        f = cv2.resize(sm, (W, H), interpolation=cv2.INTER_LINEAR)
    return f

# ---------- timeline ----------
B = BAR; b = BEAT
SC = [  # (start, end, clip)
    (0 * B, 2 * B, Clip("px15459706.mp4", 2.0, 2 * B + 0.6, x0=0.38, x1=0.50, z0=1.0, z1=1.06)),
    (2 * B, 4 * B, Clip("px31360109.mp4", 3.0, 2 * B + 0.6, x0=0.47, x1=0.53, z0=1.04, z1=1.0)),
    (4 * B, 6 * B, Clip("4705.mp4", 2.0, 2 * B + 0.6, x0=0.62, x1=0.70, z0=1.0, z1=1.05)),
    (6 * B, 8.5 * B, Clip("px6766759.mp4", 4.0, 2.5 * B + 0.6, x0=0.5, x1=0.5, z0=1.0, z1=1.07)),
    (8.5 * B, 9.5 * B, Clip("px32243773.mp4", 0.5, 1 * B + 0.6, x0=0.40, x1=0.46, z0=1.02, z1=1.0)),
    (9.5 * B, 10.5 * B, Clip("px32243782.mp4", 1.0, 1 * B + 0.6, x0=0.50, x1=0.56, z0=1.0, z1=1.04)),
    (10.5 * B, 12 * B + 0.1, Clip("px31360109.mp4", 12.0, 1.5 * B + 0.8, x0=0.52, x1=0.50, z0=1.06, z1=1.10)),
]
TR = 0.30   # half-length of rack-focus transition

LOGO = Image.open(os.path.join(A, "logo-white.png")).convert("RGBA")
def logo_layers():
    a_ = LOGO.getchannel("A")
    sh = Image.new("RGBA", LOGO.size, (0, 0, 0, 0)); sh.putalpha(a_.point(lambda p: int(p * 0.55)))
    pad = Image.new("RGBA", (LOGO.size[0] + 24, LOGO.size[1] + 24), (0, 0, 0, 0)); pad.paste(sh, (12, 12)); sh = pad.filter(ImageFilter.GaussianBlur(5))
    mk = Image.new("RGBA", LOGO.size, (246, 243, 236, 255)); mk.putalpha(a_)
    return to_arr(sh), to_arr(mk)
LSH, LMK = logo_layers()

def scene_frame(k, t):
    s, e, c = SC[k]
    lt = t - s
    f = c.frame(clamp(lt, 0, c.dur))
    return grade(f, centre=0.58 if k < 6 else 0.36, extra=0.0 if k < 6 else 0.34 * eo_cubic(clamp((t - s) / 0.8)))

def footage(t):
    # which scene; rack-focus across boundaries
    k = 0
    for j, (s, e, c) in enumerate(SC):
        if s <= t: k = j
    s = SC[k][0]
    # close finished clips
    for j in range(len(SC)):
        if j < k - 1: SC[j][2].close()
    f = scene_frame(k, t)
    # incoming resolve
    if k > 0 and t - s < TR:
        p = (t - s) / TR                     # 0..1
        r = 18 * (1 - eo_cubic(p)); z = 1.0 + 0.035 * (1 - eo_cubic(p))
        cur = defocus(f, r, z)
        if t - s < TR * 0.45:                # brief cross-dissolve with the blurred outgoing
            prev = defocus(scene_frame(k - 1, t), 18, 1.035)
            m = (t - s) / (TR * 0.45)
            cur = prev * (1 - eio_sine(0.5 + m / 2)) / (1 - eio_sine(0.5)) * 0 + prev * (1 - m) + cur * m
        f = cur
    # outgoing defocus
    if k < len(SC) - 1:
        e_ = SC[k][1]
        if e_ - t < TR:
            p = 1 - (e_ - t) / TR
            r = 18 * (p ** 2); z = 1.0 + 0.035 * (p ** 2)
            f = defocus(f, r, z)
            f = f + 0.05 * p ** 2         # exposure breath
    return f

def overlay(f, t):
    cy = 930
    # S1
    if t < 2 * B:
        label(f, "SOURCING  ·  QUALITY CONTROL", cy - 110, t, 0.15, out_t=2 * B - 0.42)
        statement(f, "5,000 pieces.", F_BIG, IVORY, cy - 20, t, 0.35, out_t=2 * B - 0.45)
        statement(f, "The inspector checks 200.", F_MIDI, IVORY, cy + 130, t, B + 0.0, out_t=2 * B - 0.40)
    # S2
    elif t < 4 * B:
        t0 = 2 * B
        statement(f, "That’s AQL sampling.", F_BIG, IVORY, cy - 40, t, t0 + 0.12, out_t=4 * B - 0.45)
        im = text_im("ISO 2859-1  ·  general inspection level II", F_SMALL, SKY)
        focus_in(f, im, W / 2, cy + 130, t, t0 + B * 0.5, out_t=4 * B - 0.42)
        im2 = text_im("single sampling, normal inspection", F_SMALL, SKY)
        focus_in(f, im2, W / 2, cy + 180, t, t0 + B * 0.5 + 0.12, out_t=4 * B - 0.40)
    # S3 lookup
    elif t < 6 * B:
        t0 = 4 * B
        label(f, "THE LOOKUP", cy - 200, t, t0 + 0.05, out_t=6 * B - 0.42)
        rows = [("Lot of 3,201–10,000", F_MID, IVORY), ("Code letter L", F_MIDI, IVORY), ("Sample: 200 pieces", F_MID, IVORY)]
        for i, (txt, fn, col) in enumerate(rows):
            statement(f, txt, fn, col, cy - 120 + i * 130, t, t0 + 0.15 + i * 2 * b, out_t=6 * B - 0.45 + i * 0.03)
        # connecting ticks between rows
        for i in range(2):
            p = eo_expo(clamp((t - (t0 + 0.15 + (i + 1) * 2 * b) + 0.15) / 0.4))
            q = eio_sine(clamp((t - (6 * B - 0.45)) / 0.35))
            if p > 0 and q < 1:
                y0 = cy - 120 + i * 130 + 136; L = int(20 * p)
                f[y0:y0 + L, W // 2 - 1:W // 2 + 1] = f[y0:y0 + L, W // 2 - 1:W // 2 + 1] * (1 - 0.7 * (1 - q)) + np.array(SKY, np.float32) / 255 * 0.7 * (1 - q)
    # S4 tally
    elif t < 8.5 * B:
        t0 = 6 * B
        out = 8.5 * B - 0.42
        label(f, "MAJOR DEFECTS  ·  AQL 2.5", cy - 260, t, t0 + 0.05, out_t=out)
        # strokes: start at t0 + 1 beat, one stroke every half beat for 10, then 11th on its own beat
        ts = t0 + b
        n = 0.0
        for i in range(11):
            st = ts + i * (b / 2) if i < 10 else ts + 10 * (b / 2) + b * 1.5
            n += clamp((t - st) / 0.16)
        reject = n > 10.0
        col = CORAL if reject else (SAGE if n >= 10 else IVORY)
        tl = tally_layer(n, col)
        q = eio_sine(clamp((t - out) / 0.35))
        arr = to_arr(tl)
        put(f, shadow_of(tl, 12, 0.5), W / 2 - tl.size[0] / 2, cy - 175 + 4, 1 - q)
        put(f, arr, W / 2 - tl.size[0] / 2, cy - 175, 1 - q)
        if n >= 10 and not reject:
            statement(f, "10 found: accept.", F_MID, SAGE, cy + 90, t, ts + 9 * (b / 2) + 0.16, out_t=ts + 10 * (b / 2) + b * 1.5 - 0.05, stagger=0.05)
        if reject:
            statement(f, "11 found: reject.", F_MIDI, CORAL, cy + 90, t, ts + 10 * (b / 2) + b * 1.5 + 0.1, out_t=out, stagger=0.05)
    # S5 minor
    elif t < 9.5 * B:
        t0 = 8.5 * B; out = 9.5 * B - 0.40
        label(f, "MINOR DEFECTS  ·  AQL 4.0", cy - 150, t, t0 + 0.05, out_t=out)
        statement(f, "Up to 14: accept.", F_MID, IVORY, cy - 60, t, t0 + 0.12, out_t=out)
        statement(f, "15 or more: reject.", F_MIDI, IVORY, cy + 70, t, t0 + 2 * b, out_t=out)
    # S6 tip
    elif t < 10.5 * B:
        t0 = 9.5 * B; out = 10.5 * B - 0.40
        label(f, "THE TIP", cy - 150, t, t0 + 0.05, out_t=out)
        statement(f, "Put the AQL in your PO", F_MID, IVORY, cy - 60, t, t0 + 0.10, out_t=out)
        statement(f, "before production starts.", F_MIDI, IVORY, cy + 70, t, t0 + 2 * b, out_t=out)
    # S7 end card
    else:
        t0 = 10.5 * B
        statement(f, "Checked", F_END, IVORY, cy - 120, t, t0 + 0.15)
        statement(f, "before it ships.", F_ENDI, IVORY, cy + 20, t, t0 + 0.15 + b)
        im = text_im("linkwinco.com", F_URL, IVORY, tracking=2)
        focus_in(f, im, W / 2, cy + 210, t, t0 + 0.15 + 2 * b)
        lab = text_im("SOURCING  ·  INSPECTION  ·  SHIPPING FROM CHINA", F_LAB, SKY, tracking=5)
        focus_in(f, lab, W / 2, cy + 300, t, t0 + 0.15 + 2.5 * b)

def render_frame(i):
    t = i / FPS
    f = footage(t)
    overlay(f, t)
    lo = 0.66 * eo_cubic(clamp((t - 0.8) / 1.0))
    put(f, LSH, 88 - 12, 1478 - 12 + 3, lo)
    put(f, LMK, 88, 1478, lo)
    # gentle fade to umber in the last 0.5 s for a clean loop point
    endf = clamp((t - (DUR - 0.5)) / 0.5)
    if endf > 0: f = f * (1 - 0.6 * endf) + UMB * 0.6 * endf
    return np.clip(grain(f, i) * 255 + 0.5, 0, 255).astype(np.uint8)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(OUT, "video-silent.mp4")
    if len(sys.argv) > 2 and sys.argv[2] == "frames":
        want = sorted(int(x) for x in sys.argv[3].split(","))
        for i in range(max(want) + 1):
            fr = render_frame(i) if i in want else None
            if i in want: Image.fromarray(fr).save(os.path.join(out, f"f{i:04d}.jpg"), quality=90)
            elif False:
                # advance decoders cheaply
                t = i / FPS
                for j, (s, e, c) in enumerate(SC):
                    if s - TR <= t < e + TR: c.read_to(int(round((t - s) * FPS)))
        sys.exit()
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-preset", "medium", "-crf", "16", "-pix_fmt", "yuv420p", "-profile:v", "high", "-movflags", "+faststart", out],
                         stdin=subprocess.PIPE)
    for i in range(NF):
        p.stdin.write(render_frame(i).tobytes())
        if i % 60 == 0: print(i, NF, flush=True)
    p.stdin.close(); p.wait()
