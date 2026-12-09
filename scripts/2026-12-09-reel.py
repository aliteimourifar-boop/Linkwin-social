"""LinkWin daily Reel, 9 Dec 2026 — "Heat Code": how to read a silicomanganese grade (FeMn65Si17).

ART DIRECTION: "Heat Code" — documentary molten-metal footage in a wide 16:9 window (native-resolution
  downscale, no vertical upscaling) on a carbon page; a single persistent grade code "FeMn65Si17" set huge
  in Syne 800 above it, whose segments heat up (ash -> molten amber) as each part is explained; an amber
  underline glides between segments; statements rise word by word; footage changes with a left-to-right
  molten-edge wipe on the bar line; window "punch-settle" (1.05 -> 1.0) on each cut. Film grain dither.
Palette: carbon #0D0C0B, ember-dark #1C130D, paper #F6F3EC, ash #5E5750, molten #FF8F3A, glow #FFC46B.
Type: Syne 800 (code, end card), Syne 700 (statements), IBM Plex Mono 500 (labels / spec rows).
Music: Arulo "Need for speed" (Mixkit Stock Music Free License), trap, ~93.3 BPM (onset-grid fit: beat 0.6428 s), from the 12.014 s drop,
  11 bars x 2.5712 s = 28.28 s; cuts on bar lines.
Footage: Mixkit Free Stock Video License — 17024 Liquid metal and steam, 16059 Metal furnace in the factory,
  20977 Molten metal in a workshop, 20906 Molten metal in a foundry, 17023 Red-hot metal sheets going out of
  the furnace, 17026 Metal hooks cranes in a factory.
Facts: GB/T 4008-2024 (SAMR/SAC, in force 1 Jan 2025): grade names give the LOWER limits of Mn and Si mass
  fraction; FeMn65Si17: Mn >= 65.0 %, Si >= 17.0 %, C <= 1.8 %, P <= 0.25 % (class III), S <= 0.04 %; used as
  alloying agent, compound deoxidiser and desulphuriser in steelmaking and casting. ZCE SiMn futures rules
  (2026): benchmark FeMn65Si17, size 10–60 mm.
"""
import os, subprocess, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "posts", "2026-12-09", "reel")
A = os.path.join(OUT, "assets")
FOOT = "/workspace/linkwin-2026-12-09/footage"
W, H, FPS = 1080, 1920, 30
B = 2.5712
DUR = 11 * B
NF = int(round(DUR * FPS))
CARBON = np.array([13, 12, 11], np.float32)
PAPER = (246, 243, 236); ASH = (94, 87, 80); MOLTEN = (255, 143, 58); GLOW = (255, 196, 107)
WIN_Y, WIN_H = 700, 760

def fit(path, text, maxw, start):
    sz = start
    while ImageFont.truetype(path, sz).getlength(text) > maxw: sz -= 2
    return ImageFont.truetype(path, sz)
F_CODE = fit(os.path.join(A, "syne-latin-800-normal.ttf"), "FeMn65Si17", 900, 200)
F_ST = ImageFont.truetype(os.path.join(A, "syne-latin-700-normal.ttf"), 58)
F_MONO = ImageFont.truetype(os.path.join(A, "ibm-plex-mono-latin-500-normal.ttf"), 26)
F_MONO_L = ImageFont.truetype(os.path.join(A, "ibm-plex-mono-latin-500-normal.ttf"), 34)
F_URL = fit(os.path.join(A, "syne-latin-800-normal.ttf"), "linkwinco.com", 840, 100)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def seg(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= a)
def eo_expo(x): return 1 - 2 ** (-10 * x) if x < 1 else 1.0
def eo_cubic(x): return 1 - (1 - x) ** 3
def eio_cubic(x): return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
def smooth(x): return x * x * (3 - 2 * x)

# ---------------------------------------------------------------- scenes
# (start bar, end bar, clip id, clip in-point, statement, code state, extra)
SC = [
 (0, 1, "17024", 1.0, "Can you read this grade?", "hook", None),
 (1, 2, "16059", 0.6, "Silicomanganese: iron alloyed with manganese and silicon.", "elem", None),
 (2, 3, "20977", 0.4, "65 means at least 65.0% manganese.", "mn", None),
 (3, 4, "20906", 0.4, "17 means at least 17.0% silicon.", "si", None),
 (4, 6, "17023", 0.4, "The name gives minimums. The limits sit in the standard.", "dim", "limits"),
 (6, 8, "17024", 5.4, "Steelmakers add it to deoxidise and alloy molten steel.", "all", "use"),
 (8, 10, "17026", 1.0, "Quote to GB/T 4008-2024 and agree the lump size, e.g. 10–60 mm.", "all", "tip"),
 (10, 11, "17023", 5.2, "Ferroalloys, specified properly.", "end", "end"),
]

# ---------------------------------------------------------------- footage
def load_clip(cid, t0, dur):
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{t0}", "-i", os.path.join(FOOT, f"{cid}.mp4"), "-t", f"{dur+0.2}",
           "-vf", f"fps={FPS},scale=1419:798:flags=lanczos,unsharp=5:5:0.55,eq=contrast=1.07:saturation=1.06:gamma=0.98,colorbalance=rs=0.03:bs=-0.03",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    arr = np.frombuffer(raw, np.uint8).reshape(-1, 798, 1419, 3)
    return arr

CLIPS = []
for (b0, b1, cid, tin, *_r) in SC:
    CLIPS.append(load_clip(cid, tin, (b1 - b0) * B + 0.6))

VIG = None
def window_frame(i, t):
    """Footage for scene i at local time t, with punch-settle."""
    arr = CLIPS[i]
    k = min(len(arr) - 1, int(t * FPS))
    fr = arr[k]
    s = 1.05 - 0.05 * eo_cubic(seg(t, 0, 0.9))
    s1 = 1 + (s - 1) * 1.0
    ch = 798 / (1 + (s1 - 1) + 0.05 * 0) / (1.05 if s1 >= 1.05 else 1.0) if False else 798 / (1 + (s1 - 1))
    cw = ch * 1080 / 760
    x0 = (1419 - cw) / 2; y0 = (798 - ch) / 2
    im = Image.fromarray(fr).resize((1080, 760), Image.Resampling.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
    return np.asarray(im, np.float32)

yy, xx = np.mgrid[0:WIN_H, 0:W].astype(np.float32)
VIG = 1 - 0.35 * (((xx - W / 2) / (W / 2)) ** 2 * 0.6 + ((yy - WIN_H / 2) / (WIN_H / 2)) ** 2 * 0.9)
VIG = np.clip(VIG, 0.55, 1)[..., None]
SCRIM = (1 - 0.5 * np.clip((yy - (WIN_H - 240)) / 240, 0, 1) ** 1.6)[..., None]

# background: carbon + warm glow behind window
gy, gx = np.mgrid[0:H, 0:W].astype(np.float32)
d = np.sqrt(((gx - W / 2) / 900) ** 2 + ((gy - (WIN_Y + WIN_H / 2)) / 760) ** 2)
glow = np.clip(1 - d, 0, 1) ** 2
BG = CARBON + glow[..., None] * (np.array([28, 7, 2], np.float32))

# ---------------------------------------------------------------- code line
CODE = [("Fe", "e"), ("Mn", "e"), ("65", "mn"), ("Si", "e"), ("17", "si")]
def text_img(s, font, color):
    l, t, r, b = font.getbbox(s)
    im = Image.new("RGBA", (r - l + 8, b - t + 8), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((4 - l, 4 - t), s, font=font, fill=color)
    return im, l, t

chars = []
x = 0
full = "".join(s for s, _ in CODE)
total_w = F_CODE.getlength(full)
X0 = (W - total_w) / 2
CODE_Y = 318
segx = []
for si, (s, kind) in enumerate(CODE):
    sx = X0 + F_CODE.getlength(full[:sum(len(c[0]) for c in CODE[:si])])
    segx.append((sx, F_CODE.getlength(s)))
    for ci, ch in enumerate(s):
        cx = sx + F_CODE.getlength(s[:ci])
        ims = {c: text_img(ch, F_CODE, c) for c in (PAPER, ASH, MOLTEN)}
        chars.append((si, cx, ims))
_, _, CODE_TOP = text_img("F", F_CODE, PAPER)
CODE_UL = F_CODE.getbbox("F")[3] + 22
print("code size", F_CODE.size, "url", F_URL.size)

def seg_color(state, si):
    kind = CODE[si][1]
    if state == "hook": return PAPER
    if state == "elem": return MOLTEN if kind == "e" else ASH
    if state == "mn": return MOLTEN if si in (1, 2) else ASH
    if state == "si": return MOLTEN if si in (3, 4) else ASH
    if state == "dim": return ASH
    return PAPER

def underline_target(state):
    if state == "elem": return (segx[0][0], segx[3][0] + segx[3][1] - segx[0][0])
    if state == "mn": return (segx[1][0], segx[2][0] + segx[2][1] - segx[1][0])
    if state == "si": return (segx[3][0], segx[4][0] + segx[4][1] - segx[3][0])
    return None

# ---------------------------------------------------------------- statements (word layout)
def layout_words(text, font, maxw, x0, y0, lh, align="left"):
    words = text.split(" "); lines = [[]]; cur = 0
    sp = font.getlength(" ")
    for w_ in words:
        wl = font.getlength(w_)
        if lines[-1] and cur + sp + wl > maxw:
            lines.append([]); cur = 0
        cur += (sp if lines[-1] else 0) + wl; lines[-1].append(w_)
    out = []
    for li, ln in enumerate(lines):
        lw = sum(font.getlength(w_) for w_ in ln) + sp * (len(ln) - 1)
        x = x0 if align == "left" else (W - lw) / 2
        for w_ in ln:
            im, l, t = text_img(w_, font, PAPER)
            out.append((im, x + l - 4, y0 + li * lh + t - 4))
            x += font.getlength(w_) + sp
    return out

ST = [layout_words(s[4], F_ST, 900, 90, 468, 74, "left") for s in SC]

LIMITS = [("C", "max 1.8%"), ("P", "max 0.25%"), ("S", "max 0.04%")]
LIM_IMG = []
for k, v in LIMITS:
    a, l1, t1 = text_img(k, F_MONO_L, MOLTEN); b, l2, t2 = text_img(v, F_MONO_L, PAPER)
    LIM_IMG.append((a, b))
KICK, _, _ = text_img("GRADE READER  ·  GB/T 4008-2024", F_MONO, (190, 180, 168))
USE_L, _, _ = text_img("ALLOYING AGENT  ·  DEOXIDISER", F_MONO, (190, 180, 168))
TIP_L, _, _ = text_img("SPEC  ·  SIZE  ·  BASIS", F_MONO, (190, 180, 168))
URL, _, _ = text_img("linkwinco.com", F_URL, PAPER)
URL_SUB, _, _ = text_img("LINKWIN TRADING  ·  FERROALLOYS", F_MONO, (214, 204, 190))
LOGO = Image.open(os.path.join(A, "logo-white.png")).convert("RGBA")

def edge_strip():
    w_ = 90
    a = np.zeros((WIN_H, w_), np.float32)
    xs = np.arange(w_) - w_ / 2
    prof = np.exp(-(xs / 10) ** 2) * 0.85 + np.exp(-(xs / 1.6) ** 2)
    a[:] = prof[None, :]
    return a
EDGE = edge_strip()

def put(canvas, im, x, y, alpha=1.0):
    if alpha <= 0.003: return
    if alpha < 1:
        im = im.copy(); im.putalpha(im.getchannel("A").point(lambda p: int(p * alpha)))
    canvas.alpha_composite(im, (int(round(x)), int(round(y))))

rng = np.random.default_rng(9)
GRAIN = [rng.normal(0, 3.2, (H // 2, W // 2, 1)).astype(np.float32) for _ in range(8)]

def scene_at(t):
    for i, s in enumerate(SC):
        if t < s[1] * B or i == len(SC) - 1: return i
    return len(SC) - 1

def render(fi):
    t = fi / FPS
    i = scene_at(t); s = SC[i]; ts = s[0] * B; te = s[1] * B; lt = t - ts
    frame = BG.copy()
    # ---- window
    open_k = eo_expo(seg(t, 0.0, 0.42))
    cur = window_frame(i, lt)
    WIPE = 0.42
    if i > 0 and lt < WIPE:
        prev = window_frame(i - 1, t - SC[i - 1][0] * B)
        p = eio_cubic(lt / WIPE); ex = int(p * (W + 90)) - 45
        mask = (np.arange(W) < ex).astype(np.float32)[None, :, None]
        win = cur * mask + prev * (1 - mask)
    else:
        win = cur; ex = None
    win = win * VIG * SCRIM
    if s[6] == "end":
        k = smooth(seg(lt, 0.0, 0.7))
        win = win * (1 - 0.62 * k)
    hh = int(WIN_H * open_k)
    if hh > 0:
        y0 = WIN_Y + (WIN_H - hh) // 2
        frame[y0:y0 + hh] = win[(WIN_H - hh) // 2:(WIN_H - hh) // 2 + hh]
        if ex is not None and -45 < ex < W + 45:
            xa = max(0, ex - 45); xb = min(W, ex + 45)
            e = EDGE[:, (xa - ex + 45):(xb - ex + 45)][..., None]
            col = np.array(GLOW, np.float32)
            frame[WIN_Y:WIN_Y + WIN_H, xa:xb] = frame[WIN_Y:WIN_Y + WIN_H, xa:xb] * (1 - e * .9) + col * e * .9
        # hairline frame
        frame[y0:y0 + 1, 90:W - 90] = frame[y0:y0 + 1, 90:W - 90] * 0.4 + np.array(PAPER) * 0.6 * 0.0 + 0
    g = GRAIN[fi % 8]
    g = np.repeat(np.repeat(g, 2, 0), 2, 1)
    frame = np.clip(frame + g, 0, 255).astype(np.uint8)
    im = Image.fromarray(frame).convert("RGBA")

    # ---- kicker
    kick_a = smooth(seg(t, 0.5, 1.0)) * (1 - smooth(seg(t, 10 * B, 10 * B + 0.4)))
    put(im, KICK, 90, 252, kick_a * 0.95)

    # ---- code line
    code_out = smooth(seg(t, 10 * B, 10 * B + 0.45))
    state = s[5]
    prev_state = SC[i - 1][5] if i > 0 else "hook"
    ck = smooth(seg(lt, 0.0, 0.35))
    for n, (si, cx, ims) in enumerate(chars):
        # hook drop-in
        d0 = 0.04 + n * 0.045
        p = eo_expo(seg(t, d0, d0 + 0.55))
        dy = -90 * (1 - p)
        a = seg(t, d0, d0 + 0.18)
        cy = CODE_Y + dy - 18 * code_out
        a *= (1 - code_out)
        if a <= 0: continue
        c_now, c_prev = seg_color(state, si), seg_color(prev_state, si)
        if state == "end": c_now = PAPER
        if i == 0:
            # hook: amber heat flash on landing, cooling to paper
            heat = 1 - smooth(seg(t, d0 + 0.35, d0 + 1.2))
            put(im, ims[PAPER][0], cx + ims[PAPER][1] - 4, cy + ims[PAPER][2] - 4, a)
            put(im, ims[MOLTEN][0], cx + ims[PAPER][1] - 4, cy + ims[PAPER][2] - 4, a * heat)
            if p < 0.9:  # motion smear
                for gk in (1, 2):
                    put(im, ims[MOLTEN][0], cx + ims[PAPER][1] - 4, cy - 26 * gk * (1 - p) + ims[PAPER][2] - 4, a * 0.25 / gk)
        else:
            base = ims[c_prev] if c_prev != c_now else ims[c_now]
            put(im, ims[c_prev][0], cx + ims[c_prev][1] - 4, cy + ims[c_prev][2] - 4, a * (1 - ck) if c_prev != c_now else a)
            if c_prev != c_now:
                put(im, ims[c_now][0], cx + ims[c_now][1] - 4, cy + ims[c_now][2] - 4, a * ck)
    # underline glide
    tgt = underline_target(state); ptgt = underline_target(prev_state)
    if tgt or ptgt:
        k = eio_cubic(seg(lt, 0.0, 0.5))
        if tgt and ptgt:
            ux = ptgt[0] + (tgt[0] - ptgt[0]) * k; uw = ptgt[1] + (tgt[1] - ptgt[1]) * k; ua = 1
        elif tgt:
            ux, uw = tgt[0] + tgt[1] / 2 * (1 - k), tgt[1] * k; ua = 1
        else:
            ux, uw = ptgt[0] + ptgt[1] / 2 * k, ptgt[1] * (1 - k); ua = 1
        if uw > 1:
            dr = ImageDraw.Draw(im)
            dr.rectangle([ux, CODE_Y + CODE_UL, ux + uw, CODE_Y + CODE_UL + 7], fill=MOLTEN + (int(255 * ua),))

    # ---- statement words
    words = ST[i]
    out_k = 0 if i == len(SC) - 1 else smooth(seg(t, te - 0.24, te - 0.02))
    for n, (wim, wx, wy) in enumerate(words):
        d0 = 0.12 + n * 0.042
        p = eo_expo(seg(lt, d0, d0 + 0.6))
        a = seg(lt, d0, d0 + 0.22) * (1 - out_k)
        if a <= 0: continue
        put(im, wim, wx, wy + 34 * (1 - p) - 14 * out_k, a)

    # ---- extras below window
    ylow = WIN_Y + WIN_H - 74
    if s[6] == "limits":
        for n, (ka, vb) in enumerate(LIMITS and LIM_IMG):
            d0 = B * 0.5 + n * B * 0.25   # on beats in the 2nd half of bar 5
            p = eo_cubic(seg(lt, d0, d0 + 0.4)); a = seg(lt, d0, d0 + 0.2) * (1 - out_k)
            x = 90 + n * 312
            put(im, ka, x, ylow + 14 * (1 - p), a); put(im, vb, x + ka.width + 10, ylow + 14 * (1 - p), a)
    if s[6] == "use":
        put(im, USE_L, 90, ylow + 6, smooth(seg(lt, 0.5, 0.9)) * (1 - out_k) * .95)
    if s[6] == "tip":
        put(im, TIP_L, 90, ylow + 6, smooth(seg(lt, 0.5, 0.9)) * (1 - out_k) * .95)
    if s[6] == "end":
        p = eo_expo(seg(lt, 0.25, 1.0)); a = seg(lt, 0.25, 0.55)
        put(im, URL, (W - URL.width) / 2, WIN_Y + WIN_H / 2 - URL.height / 2 - 18 + 26 * (1 - p), a)
        rw = int(300 * eo_cubic(seg(lt, 0.45, 1.05)))
        if rw > 0:
            ImageDraw.Draw(im).rectangle([W / 2 - rw / 2, WIN_Y + WIN_H / 2 + 52, W / 2 + rw / 2, WIN_Y + WIN_H / 2 + 54], fill=MOLTEN + (255,))
        put(im, URL_SUB, (W - URL_SUB.width) / 2, WIN_Y + WIN_H / 2 + 74, smooth(seg(lt, 0.6, 1.0)) * .95)

    # ---- logo: lower-left 1 Dec grid, fade-in 1.0–2.2 s, 66% opacity, drop shadow only
    f = smooth(seg(t, 1.0, 2.2))
    if f > 0.01:
        op = 0.66 * f
        a_ = LOGO.getchannel("A")
        sh = Image.new("RGBA", LOGO.size, (0, 0, 0, 0)); sh.putalpha(a_.point(lambda p_: int(p_ * 0.55 * op)))
        sh = sh.filter(ImageFilter.GaussianBlur(5))
        mk = LOGO.copy(); mk.putalpha(a_.point(lambda p_: int(p_ * op)))
        im.alpha_composite(sh, (86, 1481)); im.alpha_composite(mk, (88, 1478))
    return im.convert("RGB")

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "video"
    if mode == "frames":
        os.makedirs(os.path.join(OUT, "preview"), exist_ok=True)
        for tt in [float(x) for x in sys.argv[2:]]:
            render(int(tt * FPS)).save(os.path.join(OUT, "preview", f"f-{tt:05.2f}.jpg"), quality=90)
        sys.exit(0)
    silent = os.path.join(OUT, "video-silent.mp4")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-tune", "film", silent],
                         stdin=subprocess.PIPE)
    for fi in range(NF):
        p.stdin.write(render(fi).tobytes())
        if fi % 120 == 0: print("frame", fi, "/", NF, flush=True)
    p.stdin.close(); p.wait()
    print("done", silent)
