"""LinkWin daily Reel, 10 Dec 2026 — "Route Sheet": ship to gate in four moves (how an import box leaves a container terminal).

ART DIRECTION: "Route Sheet" — a light concrete editorial page that the camera travels DOWN, stage by stage,
  like following a box through the terminal. Each stage = an uppercase Space Grotesk label on a thin vertical
  route line (left), a DM Serif Display statement whose lines rise from masks, a full-width 16:9 documentary
  footage band (real port footage, parallax inside the band, punch-settle on arrival) and a small spec note.
  Transitions are eased vertical camera moves (quart in-out) with true multi-sample motion blur, landing on bar
  lines; the active route node fills ultramarine. End: route line terminates at linkwinco.com.
  Not a footage window on a dark page (9 Dec), not object motion (7 Dec), not desk film (6 Dec), not signage (5 Dec).
Palette: concrete #E7E5E0, ink #16181C, steel #6B7079, rule #C9C6BF, ultramarine #2B4BEE.
Type: DM Serif Display Regular/Italic (statements, end line) + Space Grotesk 500/700 (labels, notes, URL).
Music: Alejandro Magaña "Digital Clouds" (Mixkit Stock Music Free License), chillout electronic, ~129 BPM
  (beat-fit 0.46513 s, bar 1.86053 s), from the 29.939 s section downbeat, 13 bars = 24.19 s, 1.6 s fade-out.
Footage: Wikimedia Commons — "Aerial views of a container terminal at the Port of Cork, Cork, Ireland.webm"
  (CC BY 3.0, 4K; hook, quay crane, straddle carrier, end), "Malta - Birzebbuga - ... Freeport (Freeport centre)
  04 (1) ies.webm" (Frank Vincentz, CC BY-SA 3.0; yard gantry), "Container reach stacker, Port of Rauma.webm"
  (CC BY 3.0; reach stacker loads a truck); Mixkit 4209 "Empty cargo ship waiting at the port" (Mixkit Free Stock
  Video License, Full HD free download). Mixkit 4011/4012/4450 were dropped (already used in the 8 Dec Reel);
  720p-only Mixkit clips 31011/31019/30393 rejected (Mixkit Restricted License, personal use only).
Facts: generic terminal process (import): STS quay crane discharges -> horizontal transport (terminal tractor,
  straddle carrier, AGV) -> yard stacking (RTG/RMG) -> gate-out by external truck after customs release and the
  carrier's delivery order; terminals give free storage time, then charge storage. No statistics on screen.
"""
import os, subprocess, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "posts", "2026-12-10", "reel")
A = os.path.join(OUT, "assets")
FOOT = "/workspace/linkwin-2026-12-10/footage"
W, H, FPS = 1080, 1920, 30
B = 1.860529
NBARS = 13
DUR = NBARS * B
NF = int(round(DUR * FPS))
SH = 1700                      # page height per stage
CONCRETE = (231, 229, 224); INK = (22, 24, 28); STEEL = (107, 112, 121); RULE = (201, 198, 191); ULTRA = (43, 75, 238)
BAND_Y, BAND_H = 800, 760
TX = 112

F_LAB = ImageFont.truetype(os.path.join(A, "space-grotesk-latin-700.ttf"), 25)
F_NOTE = ImageFont.truetype(os.path.join(A, "space-grotesk-latin-500.ttf"), 27)
F_ST = ImageFont.truetype(os.path.join(A, "DMSerifDisplay-Regular.ttf"), 80)
F_END = ImageFont.truetype(os.path.join(A, "DMSerifDisplay-Italic.ttf"), 96)
F_URL = ImageFont.truetype(os.path.join(A, "space-grotesk-latin-700.ttf"), 64)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def seg(t, a, b): return clamp((t - a) / (b - a)) if b > a else float(t >= a)
def eo_expo(x): return 1 - 2 ** (-10 * x) if x < 1 else 1.0
def eo_cubic(x): return 1 - (1 - x) ** 3
def eio_quart(x): return 8 * x ** 4 if x < .5 else 1 - (-2 * x + 2) ** 4 / 2

# stage: (arrive bar, label, statement, note, clip, in-point, scale, focus x, focus y)
ST = [
 (0, "IMPORT BOX · TERMINAL ROUTE", "Ship to gate in four moves.", "How a container leaves the port", "cork.webm", 1.0, 1.0, .5, .5),
 (2, "01 — QUAY CRANE", "The quay crane lifts the box off the ship.", "Ship-to-shore (STS) crane", "cork.webm", 74.2, 1.0, .5, .5),
 (4, "02 — TRANSFER", "A terminal truck or straddle carrier runs it to the yard.", "Terminal tractor · straddle carrier · AGV", "cork.webm", 58.2, 1.0, .5, .5),
 (6, "03 — YARD", "It waits in the yard stack until it is released.", "Stacked by yard gantry or reach stacker", "malta04.webm", 10.0, 1.0, .5, .6),
 (8, "04 — GATE OUT", "Cleared and released, it leaves by truck through the gate.", "Customs release + the carrier’s delivery order", "rauma.webm", 0.0, 1.0, .5, .5),
 (10, "TIP", "Ask for the terminal’s free storage days before the ship arrives.", "After free time, storage charges start", "4209.mp4", 2.0, 1.0, .5, .5),
 (11, None, None, None, "cork.webm", 122.0, 1.0, .5, .5),   # end card
]
ARR = [s[0] * B for s in ST]

# ---------------------------------------------------------------- camera
def cam(t):
    y = 0.0
    for k in range(1, len(ST)):
        a = ARR[k] - 0.52; b = ARR[k] + 0.14
        y += SH * eio_quart(seg(t, a, b))
    return y

# ---------------------------------------------------------------- footage
BW, BH = 1200, 844     # band source (parallax headroom)
def load_clip(cid, t0, dur, sc, fx, fy):
    src = os.path.join(FOOT, cid)
    sh = int(round(BH * sc / 2) * 2); sw = int(round(sh * 16 / 9 / 2) * 2)
    cx = int((sw - BW) * fx); cy = int((sh - BH) * fy)
    vf = (f"fps={FPS},scale={sw}:{sh}:flags=lanczos,crop={BW}:{BH}:{cx}:{cy},"
          f"eq=contrast=1.04:saturation=0.92:gamma=1.0,unsharp=5:5:0.35")
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{t0}", "-i", src, "-t", f"{dur}", "-vf", vf,
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, BH, BW, 3)

CL = {}
def clip_window(k):
    """global time window during which stage k's band can be on screen"""
    a = ARR[k - 1] - 0.6 if k > 0 else 0.0
    b = ARR[k + 1] + 0.3 if k + 1 < len(ARR) else DUR
    return a, b
if __name__ == "__main__":
    for k, s in enumerate(ST):
        if s[4] is None: continue
        a, b = clip_window(k)
        CL[k] = load_clip(s[4], s[5], b - a + 0.3, s[6], s[7], s[8])
        print("clip", k, s[4], CL[k].shape, flush=True)

def band_img(k, t, screen_y):
    arr = CL[k]; a, _ = clip_window(k)
    fi = min(len(arr) - 1, max(0, int((t - a) * FPS)))
    fr = arr[fi]
    # parallax: band content drifts slower than the page
    par = clamp((screen_y - BAND_Y) * 0.06, -50, 50)
    settle = 1.0 + 0.045 * (1 - eo_cubic(seg(t, ARR[k] - 0.1, ARR[k] + 1.1))) if k > 0 else 1.0 + 0.045 * (1 - eo_cubic(seg(t, 0, 1.2)))
    cw, ch = 1080 / settle, BAND_H / settle
    x0 = (BW - cw) / 2; y0 = (BH - ch) / 2 - par
    y0 = clamp(y0, 0, BH - ch)
    return Image.fromarray(fr).resize((W, BAND_H), Image.Resampling.BICUBIC, box=(x0, y0, x0 + cw, y0 + ch))

# ---------------------------------------------------------------- text
def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        tr = (cur + " " + w_).strip()
        if font.getlength(tr) <= maxw: cur = tr
        else: lines.append(cur); cur = w_
    lines.append(cur); return lines

def tracked(text, font, fill, track):
    wdt = int(sum(font.getlength(c) for c in text) + track * len(text)) + 8
    l, t_, r, b = font.getbbox("ÁgQ")
    im = Image.new("RGBA", (wdt, b - t_ + 10), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = 0
    for c in text:
        d.text((x, 4 - t_), c, font=font, fill=fill); x += font.getlength(c) + track
    return im

def line_img(s, font, fill):
    l, t_, r, b = font.getbbox(s + "gÁ")
    asc, desc = font.getmetrics()
    im = Image.new("RGBA", (int(font.getlength(s)) + 12, asc + desc + 8), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((4, 2), s, font=font, fill=fill); return im

PRE = []
for k, s in enumerate(ST):
    if s[1] is None: PRE.append(None); continue
    lines = [line_img(x, F_ST, INK + (255,)) for x in wrap(s[2], F_ST, 870)]
    PRE.append(dict(lab=tracked(s[1], F_LAB, ULTRA + (255,), 4.2), lines=lines,
                    note=line_img(s[3], F_NOTE, STEEL + (255,))))
END_LS = [line_img("Every move,", F_END, INK + (255,)), line_img("accounted for.", F_END, INK + (255,))]
URL = tracked("linkwinco.com", F_URL, INK + (255,), 1.5)
LOGO = Image.open(os.path.join(A, "logo-white.png")).convert("RGBA")

def put(canvas, im, x, y, alpha=1.0, clip=None):
    if alpha <= 0.003: return
    if alpha < 0.999:
        im = im.copy(); im.putalpha(im.getchannel("A").point(lambda p: int(p * alpha)))
    if clip is not None:   # clip=(top,bottom) mask in canvas coords
        top, bot = clip
        y0 = int(round(y)); h = im.height
        a0 = max(0, int(top) - y0); a1 = min(h, int(bot) - y0)
        if a1 <= a0: return
        im = im.crop((0, a0, im.width, a1)); y = y0 + a0
    canvas.alpha_composite(im, (int(round(x)), int(round(y))))

rng = np.random.default_rng(7)
GRAIN = (rng.normal(0, 2.2, (H, W, 1))).astype(np.float32)

def stage_state(k, t):
    """reveal progress for stage k text"""
    a = ARR[k] - 0.18 if k > 0 else 0.05
    return t - a

def render_page(t, cy):
    im = Image.new("RGBA", (W, H), CONCRETE + (255,))
    d = ImageDraw.Draw(im)
    # route line through the page
    top_y = 268 - cy; end_y = 268 + SH * (len(ST) - 1) + 364 - cy
    d.line([(72, max(-10, top_y)), (72, min(H + 10, end_y))], fill=RULE, width=2)
    # progress fill of route (ultramarine) up to current camera + node
    prog_y = 268 + cy * 1.0 - cy
    for k, s in enumerate(ST):
        oy = SH * k - cy
        if oy > H + 50 or oy < -SH - 50: continue
        lt = stage_state(k, t)
        node_y = oy + 268 if s[1] else oy + 632
        on = eo_cubic(clamp(lt / 0.35))
        r = 9
        d.ellipse([72 - r, node_y - r, 72 + r, node_y + r], fill=CONCRETE, outline=RULE, width=2)
        if on > 0:
            rr = r * on
            d.ellipse([72 - rr, node_y - rr, 72 + rr, node_y + rr], fill=ULTRA)
        by = oy + BAND_Y
        if by < H and by + BAND_H > 0:
            im.paste(band_img(k, t, by), (0, int(round(by))))
            d.line([(0, by - 1), (W, by - 1)], fill=INK, width=2)
        if s[1] is None:
            continue
        P = PRE[k]
        # label: slide + fade
        pa = eo_cubic(clamp(lt / 0.45))
        put(im, P["lab"], TX - 16 * (1 - pa), oy + 254, pa)
        # statement lines: mask rise, staggered
        ly = oy + 306
        for i, L in enumerate(P["lines"]):
            p = eo_expo(clamp((lt - 0.08 - i * 0.09) / 0.7))
            put(im, L, TX, ly + (1 - p) * 70, 1.0 if p > 0 else 0, clip=(ly, ly + 96))
            ly += 92
        # note under band
        pn = eo_cubic(clamp((lt - 0.45) / 0.5))
        ny = oy + 306 + 92 * len(P["lines"]) + 34
        put(im, P["note"], TX + 18 * (1 - pn), ny, pn)
        if pn > 0:
            d.line([(TX, ny - 12), (TX + 56 * pn, ny - 12)], fill=ULTRA, width=3)
    # end card stage
    k = len(ST) - 1; oy = SH * k - cy
    if oy < H:
        lt = t - (ARR[k] - 0.1)
        p = eo_expo(clamp(lt / 0.8))
        ly = oy + 300
        for i, L in enumerate(END_LS):
            p = eo_expo(clamp((lt - i * 0.1) / 0.8))
            put(im, L, TX, ly + (1 - p) * 90, 1.0 if p > 0 else 0, clip=(ly - 10, ly + 118))
            ly += 112
        rw = int(560 * eio_quart(clamp((lt - 0.35) / 0.7)))
        if rw > 0: d.rectangle([TX, oy + 560, TX + rw, oy + 563], fill=ULTRA)
        pu = eo_cubic(clamp((lt - 0.55) / 0.6))
        put(im, URL, TX, oy + 596 + 22 * (1 - pu), pu)
    return im

def render(fi):
    t = fi / FPS
    c0 = cam(t)
    v = abs(cam(t + 0.5 / FPS) - cam(t - 0.5 / FPS))
    if v > 2:
        n = 7
        acc = np.zeros((H, W, 4), np.float32)
        for j in range(n):
            tt = t + (j / (n - 1) - 0.5) * (0.5 / FPS)     # 180-degree shutter
            acc += np.asarray(render_page(t, cam(tt)), np.float32)
        arr = acc / n
    else:
        arr = np.asarray(render_page(t, c0), np.float32)
    rgb = arr[..., :3] + GRAIN
    # fade from/to nothing: none at start (hook must be instant); final 0.35 s ink dip excluded
    im = Image.fromarray(np.clip(rgb + 0.5, 0, 255).astype(np.uint8)).convert("RGBA")
    # logo: lower-left 1 Dec grid, 66 % opacity, drop shadow only; fade in 1.0–2.2 s
    f = clamp((t - 1.0) / 1.2); f = f * f * (3 - 2 * f)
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
            render(int(round(tt * FPS))).save(os.path.join(OUT, "preview", f"f-{tt:05.2f}.jpg"), quality=90)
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
