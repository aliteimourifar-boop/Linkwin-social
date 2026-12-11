#!/usr/bin/env python3
"""Thai Narak Story - 2026-12-11 lunch - "Risograph Street Food".
Two-ink riso poster: Fluorescent Pink + Riso Blue on cool off-white uncoated stock.
Multiply overprint, misregistration, ink grain, halftone lime + chilli motif.
Bebas Neue + IBM Plex Mono + Noto Sans CJK SC. No logo, no Thai SELECT mark. Do not publish."""
import os
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageFilter
from fontTools.ttLib import TTFont, TTCollection

W, H = 1080, 1920
OUT = Path(__file__).resolve().parent
FD = Path("/workspace/thai-narak-out/fonts")
BEBAS = str(FD / "bebasneue/BebasNeue-Regular.ttf")
MONO_R = str(FD / "ibmplexmono/IBMPlexMono-Regular.ttf")
MONO_B = str(FD / "ibmplexmono/IBMPlexMono-Bold.ttf")
CJK_B = "/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc"
CJK_R = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
SC = 2
FINAL = os.environ.get("FINAL_NAME", "story-2026-12-11-lunch-v2.jpg")

PAPER = np.array((240, 238, 232), np.float32)   # cool uncoated off-white #F0EEE8
PINK  = np.array((255, 72, 176), np.float32)    # riso Fluorescent Pink #FF48B0
BLUE  = np.array((0, 120, 191), np.float32)     # riso Blue #0078BF
rng = np.random.default_rng(1211)

def F(p, s, idx=None):
    return ImageFont.truetype(p, s, index=idx) if idx is not None else ImageFont.truetype(p, s)

def check(path, text, idx=None):
    cm = TTCollection(path).fonts[idx].getBestCmap() if path.endswith(".ttc") else TTFont(path).getBestCmap()
    miss = [c for c in text if not c.isspace() and ord(c) not in cm]
    assert not miss, (path, miss)

T_CERT = "CERTIFIED"
T_H = ["THAI", "SELECT", "CLASSIC."]
T_AW = "2026年度泰精选推广活动 · 优秀泰餐厅"
T_AW_EN = "2026 THAI SELECT PROMOTION CAMPAIGN \u00b7 OUTSTANDING THAI RESTAURANT"
T_L = "LUNCH 11:00\u201315:00"; T_LZ = "午市"
T_M = "地铁1号线 西门口站"; T_A = "荔湾区中山七路48号 西门口广场"
check(BEBAS, "".join(T_H) + T_L); check(MONO_B, T_CERT); check(MONO_R, T_AW_EN)
for t in (T_AW, T_LZ, T_M, T_A): check(CJK_B, t, 2); check(CJK_R, t, 2)

# coverage layers (0..1) per drum
cov = {"pink": np.zeros((H, W), np.float32), "blue": np.zeros((H, W), np.float32)}
boxes = {}

def mask():
    return Image.new("L", (W, H), 0)

def lay(name, m, amt=1.0, off=(0, 0), grain=0.22):
    a = np.asarray(ImageChops.offset(m, *off), np.float32) / 255
    n = np.asarray(Image.fromarray((rng.random((H, W)) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.1)), np.float32) / 255
    a = a * (1 - grain * np.clip((n - 0.45) * 3, 0, 1))
    cov[name] = np.maximum(cov[name], a * amt)

def halftone(tone, angle, cell):
    """tone: HxW 0..1 coverage -> dot screen mask 0..1"""
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    t = np.deg2rad(angle)
    u = xx * np.cos(t) + yy * np.sin(t); v = -xx * np.sin(t) + yy * np.cos(t)
    du = (u % cell) / cell - 0.5; dv = (v % cell) / cell - 0.5
    d = np.sqrt(du ** 2 + dv ** 2)
    r = np.sqrt(np.clip(tone, 0, 1) / np.pi)  # radius for area coverage
    return np.clip((r - d) * cell * 1.2 + 0.5, 0, 1)

# ---------- motif: halftone lime half (pink + blue overprint) bleeding right ----------
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
cx, cy, R = 905, 850, 290
d = np.sqrt((xx - cx) ** 2 + (yy - cy) ** 2)
ang = np.arctan2(yy - cy, xx - cx)
disc = (d < R).astype(np.float32)
rind = ((d < R) & (d > R - 34)).astype(np.float32)
# segments: 9 wedges separated by pith lines
seg = np.abs(((ang + np.pi) / (2 * np.pi) * 9) % 1 - 0.5)
pith = (seg > 0.47) | (d < 40)
flesh = disc * (d < R - 52) * (~pith)
radial = np.clip(1 - d / R, 0, 1)
tone_b = flesh * (0.22 + 0.40 * (1 - radial)) + rind * 0.95
tone_p = flesh * (0.18 + 0.30 * radial)
ht_b = halftone(tone_b, 15, 13)
ht_p = halftone(tone_p, 75, 13)
cov["blue"] = np.maximum(cov["blue"], ht_b * 0.92)
pm = Image.fromarray((ht_p * 255).astype(np.uint8))
cov["pink"] = np.maximum(cov["pink"], np.asarray(ImageChops.offset(pm, -9, 6), np.float32) / 255 * 0.9)

# chilli: flat pink shape, lower-left, overprinted by a blue stem (misregistered)
cm = Image.new("L", (W * SC, H * SC), 0); cd = ImageDraw.Draw(cm)
pts = []
for i in range(60):
    s = i / 59
    x = 600 + 330 * s; y = 560 - 170 * s ** 1.5 + 40 * np.sin(s * np.pi)
    w = 36 * np.sin(np.pi * min(1, s * 1.05 + 0.02)) ** 0.7 + 2
    pts.append((x, y, w))
top = [((x) * SC, (y - w) * SC) for x, y, w in pts]
bot = [((x) * SC, (y + w) * SC) for x, y, w in pts[::-1]]
cd.polygon(top + bot, fill=255)
cm = cm.resize((W, H), Image.LANCZOS)
chilli_tone = np.asarray(cm, np.float32) / 255
lay("pink", cm, 0.95, grain=0.3)
sm = Image.new("L", (W * SC, H * SC), 0); sd = ImageDraw.Draw(sm)
sd.line([(592 * SC, 572 * SC), (560 * SC, 560 * SC), (536 * SC, 522 * SC)], fill=255, width=14 * SC, joint="curve")
sd.ellipse([(580 * SC, 548 * SC), (620 * SC, 590 * SC)], fill=255)
sm = sm.resize((W, H), Image.LANCZOS)
lay("blue", sm, 1.0, off=(4, -3), grain=0.25)
# halftone shadow on chilli in blue
sh = halftone(chilli_tone * np.clip((yy - 470) / 90, 0, 1) * 0.55, 15, 9)
cov["blue"] = np.maximum(cov["blue"], sh * 0.9)

# ---------- type ----------
L = 72
# CERTIFIED (pink, mono bold, tracked)
fm = F(MONO_B, 38)
m = mask(); md = ImageDraw.Draw(m); x = L; y0 = 300
for ch in T_CERT:
    md.text((x, y0), ch, font=fm, fill=255); x += fm.getlength(ch) + 14
md.line([(x + 18, y0 + 26), (W - L, y0 + 26)], fill=255, width=3)
lay("pink", m, 1.0, grain=0.15); boxes["cert"] = m.getbbox()

# Headline: Bebas stacked, blue drum; CLASSIC. on pink drum; blue overprint ghost misregistered
sizes = [312, 312, 312]
fh = [F(BEBAS, s) for s in sizes]
y = 372; lead = 0.86
for i, (t, f) in enumerate(zip(T_H, fh)):
    m = mask(); md = ImageDraw.Draw(m)
    bb = md.textbbox((0, 0), t, font=f)
    md.text((L - 6 - bb[0], y - bb[1]), t, font=f, fill=255)
    if i < 2:
        lay("blue", m, 1.0, grain=0.20)
    else:
        lay("pink", m, 1.0, grain=0.20)
        lay("blue", m, 0.38, off=(7, 5), grain=0.5)   # misregistered overprint -> purple fringe
    boxes[t] = m.getbbox()
    y += int((bb[3] - bb[1]) / 1.0 + 36)

# award line CJK (blue, bold) + English mono (pink)
fz = F(CJK_B, 46, 2)
m = mask(); md = ImageDraw.Draw(m)
ay = boxes["CLASSIC."][3] + 62
md.text((L, ay), T_AW, font=fz, fill=255)
lay("blue", m, 1.0, grain=0.12); boxes["award"] = m.getbbox()
fe = F(MONO_R, 19)
m = mask(); md = ImageDraw.Draw(m)
md.text((L + 2, boxes["award"][3] + 22), T_AW_EN, font=fe, fill=255)
lay("blue", m, 0.9, grain=0.08); boxes["award_en"] = m.getbbox()

# lunch block: big Bebas time in pink + CJK
fl = F(BEBAS, 120); flz = F(CJK_B, 64, 2)
m = mask(); md = ImageDraw.Draw(m)
ly = 1340
bb = md.textbbox((0, 0), T_L, font=fl)
lx = W - L - (bb[2] - bb[0]) - 0
md.text((lx - bb[0], ly - bb[1]), T_L, font=fl, fill=255)
lb = md.textbbox((lx - bb[0], ly - bb[1]), T_L, font=fl)
lay("blue", m, 1.0, grain=0.18); boxes["lunch"] = m.getbbox()
m = mask(); md = ImageDraw.Draw(m)
zb = md.textbbox((0, 0), T_LZ, font=flz)
md.text((L - zb[0], lb[3] - (zb[3] - zb[1]) - zb[1] + 2), T_LZ, font=flz, fill=255)
lay("pink", m, 1.0, grain=0.18); boxes["lunch_zh"] = m.getbbox()

# metro + address (mono-style small CJK, blue)
fs = F(CJK_R, 28, 2)
m = mask(); md = ImageDraw.Draw(m)
by = 1466
for t in (T_M, T_A):
    tb = md.textbbox((0, 0), t, font=fs)
    md.text((W - L - (tb[2] - tb[0]) - tb[0], by - tb[1]), t, font=fs, fill=255); by += 44
lay("blue", m, 0.95, grain=0.1); boxes["addr"] = m.getbbox()

# ---------- print: multiply drums onto paper ----------
img = PAPER[None, None, :].repeat(H, 0).repeat(W, 1)
for name, ink in (("pink", PINK), ("blue", BLUE)):
    c = cov[name][..., None]
    img = img * (1 - c + c * ink / 255.0)
# paper tooth + fibres
n = rng.normal(0, 1, (H, W)).astype(np.float32)
fib = np.asarray(Image.fromarray(((n * 0.5 + 0.5).clip(0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7)), np.float32) / 255 - 0.5
img = img * (1 + fib[..., None] * 0.05) + n[..., None] * 2.2
img = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8))
img.save(OUT / FINAL, quality=92, subsampling=0, optimize=True)

ys = [b[1] for b in boxes.values()]; ye = [b[3] for b in boxes.values()]
print("text ink y-range:", min(ys), max(ye), "| safe:", min(ys) >= 250 and max(ye) <= 1570)
for k, b in boxes.items(): print(k, b)
print(OUT / FINAL, os.path.getsize(OUT / FINAL))
