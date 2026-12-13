"""LinkWin @linkwinco_en English carousel (manual delivery), 13 Dec 2026 —
Certificate of origin: three conditions before an FTA preferential tariff applies.

CREATIVE BRIEF
Concept "Stamp Atelier": warm espresso/oxblood desk built around a real photograph of a document desk with rubber
  stamps and forms (Ylanite Koppens, Pexels License). Slide 1 = full-bleed photo, warm grade, oversized Cormorant
  Garamond headline with an italic accent. Slides 2-4 = espresso page, paper-cream "certificate" panels with a thin
  double rule and corner ticks, numbered conditions set as stamped ledger rows, a transit diagram drawn as a route
  line. Slide 5 = CTA. Distinct from today's Persian "Ink Desk" (petrol/brass, Vazirmatn) and from the 30 Nov
  "Fibre Proof" paper folio Reel.
Palette: espresso #1E1511, deep #140D0A, paper #F3EBDD, oxblood #8E2F2A, copper #C98A55, warm grey #B9AA9C.
Type: Cormorant Garamond (headlines) + Manrope (body) + IBM Plex Mono (labels).
Logo: tools/linkwin_mark.py signature() in the footer, seal in copper on dark; faint echo on the CTA slide.

FACTS (sources fetched 13 Dec 2026, saved in posts/2026-12-13/en/sources/)
- Preferential certificate of origin = document issued by an authorised body of parties to an FTA, proving entitlement
  to preferential tariff treatment. (Dongguan CCPIT, 3 Mar 2025.)
- Three conditions to enjoy FTA preferential tariffs (MOFCOM CACS, China trade remedy information site):
  1) the product is on that FTA's tariff-concession list;
  2) a preferential certificate of origin issued by a mutually recognised body, obtained by the exporter; the importer
     declares the goods together with it to its own customs. Obtained by application to an issuing body (local customs
     or CCPIT and its local branches; electronic via singlewindow.cn or co.ccpit.org) or, for China-Iceland and
     China-Switzerland FTAs, by approved-exporter origin declaration;
  3) direct transport: goods shipped directly from the exporting party to the importing party; transit through a third
     party is allowed under conditions (under customs supervision, not entering trade or consumption, no substantial
     processing); proof of no substantial processing by the transit customs may be required unless customs are
     interconnected or a single through transport document is provided.
"""
import os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature, echo

DATE = "2026-12-13"
OUT = os.path.join(ROOT, "posts", DATE, "en", "carousel")
TPL = os.path.join(ROOT, "templates")
PHOTO = "../photos/desk-documents-stamps-koppens.jpg"

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden}
body{position:relative;background:#1E1511;color:#F3EBDD;font-family:'Manrope',sans-serif;-webkit-font-smoothing:antialiased}
.serif{font-family:'Cormorant Garamond',serif}
.mono{font-family:'IBM Plex Mono',monospace}
.mast{position:absolute;left:80px;right:80px;top:64px;display:flex;justify-content:space-between;align-items:center;
  font-family:'IBM Plex Mono',monospace;font-size:20px;letter-spacing:.14em;text-transform:uppercase;color:#C98A55;
  padding-bottom:18px;border-bottom:1px solid rgba(201,138,85,.40);z-index:3}
.mast .d{color:#B9AA9C}
.foot{position:absolute;left:80px;right:80px;bottom:54px;display:flex;justify-content:space-between;align-items:flex-end;
  padding-top:22px;border-top:1px solid rgba(201,138,85,.32);z-index:3}
.foot .src{font-size:18px;line-height:1.5;color:#B9AA9C;max-width:600px}
.foot .end{display:flex;align-items:center;gap:26px}
.foot .url{font-size:23px;font-weight:600;color:#E6C29A}
.kicker{font-family:'IBM Plex Mono',monospace;font-size:21px;letter-spacing:.16em;text-transform:uppercase;color:#C98A55}
h2{font-family:'Cormorant Garamond',serif;font-weight:600;font-size:76px;line-height:1.02;margin-top:16px;color:#F3EBDD}
h2 em{font-style:italic;color:#E0A46A}
""" + MARK_CSS

SIG = '<div style="--lw-seal:#C98A55;--lw-ink:#F3EBDD;--lw-sig-h:54px">' + signature() + '</div>'

def page(body, extra=""):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../brand/fonts.css"><style>{CSS}{extra}</style></head><body>{body}</body></html>"""

def mast(i):
    return f'<div class="mast"><span>LinkWin briefing · Trade documents</span><span class="d">13 Dec 2026&ensp;·&ensp;{i} / 5</span></div>'

def foot(src):
    return f'<div class="foot"><div class="src">{src}</div><div class="end"><span class="url">linkwinco.com</span>{SIG}</div></div>'

# ---------------- slide 1 ----------------
s1_css = """
.hero{position:absolute;inset:0}
.hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:48% 58%;filter:saturate(.8) contrast(1.06) brightness(.86)}
.tint{position:absolute;inset:0;background:linear-gradient(180deg, rgba(20,13,10,.86) 0%, rgba(20,13,10,.30) 26%, rgba(30,21,17,.62) 50%, rgba(30,21,17,.95) 70%, #1E1511 84%)}
.block{position:absolute;left:80px;right:80px;top:470px;z-index:2}
.tag{display:inline-block;font-family:'IBM Plex Mono',monospace;font-size:21px;letter-spacing:.16em;text-transform:uppercase;
  color:#1E1511;background:#E0A46A;padding:9px 18px 8px}
h1{font-family:'Cormorant Garamond',serif;font-weight:600;font-size:100px;line-height:.98;margin-top:30px;color:#F3EBDD}
h1 em{font-style:italic;color:#E0A46A}
.sub{margin-top:26px;font-size:29px;line-height:1.5;color:#D9CCBE;max-width:860px}
"""
s1 = f"""<div class="hero"><img src="{PHOTO}"><div class="tint"></div></div>
{mast(1)}
<div class="block">
  <div class="tag">Certificate of origin · FTA tariffs</div>
  <h1>Expecting a lower<br>FTA duty on goods<br>from China?<br><em>Check these three conditions.</em></h1>
  <p class="sub">Buying from China under a free trade agreement? Check these before you count on the lower duty.</p>
</div>
{foot("Photo: “Desk with Documents and Stamps”, Ylanite Koppens, Pexels License")}"""

# ---------------- inner slides ----------------
inner_css = """
.strip{position:absolute;left:0;right:0;top:0;height:140px;overflow:hidden}
.strip img{width:100%;height:100%;object-fit:cover;object-position:50% 62%;filter:saturate(.7) brightness(.5)}
.strip:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(30,21,17,.35),#1E1511)}
.mast{top:164px}
.body{position:absolute;left:80px;right:80px;top:250px;z-index:2}
"""
strip = f'<div class="strip"><img src="{PHOTO}"></div>'

# slide 2: condition 1 + 2 overview? Use slide 2 for what a preferential COO is + condition 1
s2_css = inner_css + """
.panel{margin-top:34px;position:relative;background:#F3EBDD;color:#1E1511;padding:40px 44px 38px;border:1px solid #C98A55}
.panel:before{content:"";position:absolute;inset:10px;border:1px solid rgba(142,47,42,.45);pointer-events:none}
.panel .lbl{font-family:'IBM Plex Mono',monospace;font-size:19px;letter-spacing:.16em;text-transform:uppercase;color:#8E2F2A}
.panel p{font-family:'Cormorant Garamond',serif;font-size:44px;line-height:1.18;margin-top:14px;font-weight:600}
.cond{margin-top:34px;display:grid;grid-template-columns:110px 1fr;gap:26px;align-items:start;padding-top:30px;border-top:1px solid rgba(201,138,85,.32)}
.num{font-family:'Cormorant Garamond',serif;font-size:96px;line-height:.9;color:#E0A46A;font-weight:600}
.cond h3{font-size:34px;font-weight:700;color:#F3EBDD}
.cond p{margin-top:10px;font-size:27px;line-height:1.5;color:#D9CCBE}
"""
s2 = f"""{strip}{mast(2)}
<div class="body">
  <div class="kicker">Start here</div>
  <h2>What a <em>preferential</em> certificate of origin is</h2>
  <div class="panel">
    <div class="lbl">Preferential certificate of origin</div>
    <p>A document issued by an authorised body of the parties to a free trade agreement, certifying that the goods qualify for preferential tariff treatment.</p>
  </div>
  <div class="cond">
    <div class="num">01</div>
    <div><h3>The product is on the concession list</h3>
    <p>Each agreement cuts duty on its own list of products. First check that your goods, by tariff code, are on that FTA’s tariff-concession list.</p></div>
  </div>
</div>
{foot("Sources: Dongguan CCPIT, preferential certificate of origin (3 Mar 2025); MOFCOM China Trade Remedy Information, FTA preferential tariffs.")}"""

# slide 3: condition 2
s3_css = inner_css + """
.cond{margin-top:30px;display:grid;grid-template-columns:110px 1fr;gap:26px;align-items:start}
.num{font-family:'Cormorant Garamond',serif;font-size:96px;line-height:.9;color:#E0A46A;font-weight:600}
.cond h3{font-family:'Cormorant Garamond',serif;font-size:58px;font-weight:600;color:#F3EBDD;line-height:1.05}
.cards{margin-top:34px;display:grid;grid-template-columns:1fr 1fr;gap:24px}
.card{background:rgba(243,235,221,.06);border:1px solid rgba(201,138,85,.40);padding:30px 30px 28px;position:relative}
.card .lbl{font-family:'IBM Plex Mono',monospace;font-size:18px;letter-spacing:.16em;text-transform:uppercase;color:#C98A55}
.card h4{font-size:31px;font-weight:700;margin-top:12px;color:#F3EBDD}
.card p{margin-top:12px;font-size:24px;line-height:1.5;color:#D9CCBE}
.wide{margin-top:24px;border-left:4px solid #8E2F2A;background:rgba(142,47,42,.16);padding:24px 30px;font-size:26px;line-height:1.5;color:#F3EBDD}
"""
s3 = f"""{strip}{mast(3)}
<div class="body">
  <div class="kicker">Condition two</div>
  <div class="cond"><div class="num">02</div>
    <div><h3>The right certificate,<br>declared with the goods</h3></div></div>
  <div class="cards">
    <div class="card"><div class="lbl">Issued by</div><h4>Customs or CCPIT</h4>
      <p>In China, certificates of origin are issued by local customs and by CCPIT and its local branches. The exporter applies and the issuing body reviews the application.</p></div>
    <div class="card"><div class="lbl">Declared by</div><h4>The importer</h4>
      <p>To claim the preferential rate, the importer declares the goods together with the preferential certificate of origin to its own customs.</p></div>
  </div>
  <div class="wide">Applications are largely electronic, through China International Trade Single Window or the CCPIT certificate-of-origin system. For the China–Iceland and China–Switzerland FTAs, an approved exporter may instead make an origin declaration.</div>
</div>
{foot("Source: MOFCOM China Trade Remedy Information, “How can companies enjoy FTA preferential tariffs?”")}"""

# slide 4: condition 3 direct transport
s4_css = inner_css + """
.cond{margin-top:30px;display:grid;grid-template-columns:110px 1fr;gap:26px;align-items:start}
.num{font-family:'Cormorant Garamond',serif;font-size:96px;line-height:.9;color:#E0A46A;font-weight:600}
.cond h3{font-family:'Cormorant Garamond',serif;font-size:58px;font-weight:600;color:#F3EBDD;line-height:1.05}
.route{margin-top:40px;position:relative;height:150px}
.route .line{position:absolute;left:60px;right:60px;top:44px;height:3px;background:linear-gradient(90deg,#C98A55,#E0A46A)}
.node{position:absolute;top:26px;width:38px;height:38px;border-radius:50%;background:#1E1511;border:4px solid #E0A46A}
.node span{position:absolute;top:52px;left:50%;transform:translateX(-50%);white-space:nowrap;font-size:24px;font-weight:600;color:#F3EBDD}
.node.mid{border-style:dashed;border-color:#C98A55}
.node.mid span{color:#D9CCBE;font-weight:500}
.rules{margin-top:30px;display:grid;gap:18px}
.rule{display:grid;grid-template-columns:44px 1fr;gap:20px;align-items:start;font-size:27px;line-height:1.45;color:#D9CCBE}
.rule b{color:#F3EBDD}
.tick{width:40px;height:40px;border:2px solid #C98A55;display:flex;align-items:center;justify-content:center;color:#E0A46A;font-size:24px;font-weight:700}
.tip{margin-top:30px;border-left:4px solid #8E2F2A;background:rgba(142,47,42,.16);padding:22px 30px;font-size:26px;line-height:1.5;color:#F3EBDD}
"""
s4 = f"""{strip}{mast(4)}
<div class="body">
  <div class="kicker">Condition three</div>
  <div class="cond"><div class="num">03</div>
    <div><h3>Direct transport,<br>with narrow exceptions</h3></div></div>
  <div class="route">
    <div class="line"></div>
    <div class="node" style="left:42px"><span>Exporting party</span></div>
    <div class="node mid" style="left:441px"><span>Transit point</span></div>
    <div class="node" style="right:42px"><span>Importing party</span></div>
  </div>
  <div class="rules">
    <div class="rule"><div class="tick">✓</div><div>As a rule, goods must be shipped <b>directly</b> from the exporting party to the importing party.</div></div>
    <div class="rule"><div class="tick">✓</div><div>Transit through another place is allowed only if the goods stay <b>under customs supervision</b>, do not enter trade or consumption there, and undergo <b>no substantial processing</b>.</div></div>
    <div class="rule"><div class="tick">✓</div><div>Transit customs may need to certify that no substantial processing took place, unless customs are interconnected or a <b>single through transport document</b> is provided.</div></div>
  </div>
  <div class="tip">Buyer tip: agree the certificate type and the routing with your supplier before shipment, and keep the transport documents consistent with the certificate.</div>
</div>
{foot("Source: MOFCOM China Trade Remedy Information, direct transport rule for FTA preferences.")}"""

# slide 5 CTA
s5_css = """
.hero{position:absolute;inset:0;overflow:hidden}
.hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:60% 50%;filter:saturate(.7) brightness(.5)}
.tint{position:absolute;inset:0;background:linear-gradient(180deg, rgba(30,21,17,.80), rgba(30,21,17,.94) 60%, #1E1511)}
.body{position:absolute;left:80px;right:80px;top:250px;z-index:2}
h2.big{font-size:92px;margin-top:18px}
.cta{margin-top:54px;display:grid;gap:22px}
.c{display:grid;grid-template-columns:190px 1fr;align-items:center;border:1px solid rgba(201,138,85,.42);background:rgba(20,13,10,.55);padding:22px 28px}
.c b{font-family:'Cormorant Garamond',serif;font-size:46px;font-weight:600;color:#1E1511;background:#E0A46A;text-align:center;padding:6px 0 8px}
.c span{font-size:28px;color:#F3EBDD;padding-left:30px;line-height:1.4}
.urlbig{margin-top:50px;font-family:'Cormorant Garamond',serif;font-size:64px;font-weight:600;color:#E6C29A}
"""
s5 = f"""<div class="hero"><img src="{PHOTO}"><div class="tint"></div>{echo("right", "-150px", "-150px")}</div>
{mast(5)}
<div class="body">
  <div class="kicker">Keep this for your next shipment</div>
  <h2 class="big">Check the certificate<br>before you <em>count the saving.</em></h2>
  <div class="cta">
    <div class="c"><b>Save</b><span>Save this checklist for your next order from China.</span></div>
    <div class="c"><b>Share</b><span>Send it to the colleague who handles customs.</span></div>
    <div class="c"><b>DM</b><span>Tell us your product and destination, and we will help with the documents.</span></div>
  </div>
  <div class="urlbig">linkwinco.com</div>
</div>
<div class="foot"><div class="src">LinkWin Trading · sourcing, inspection and shipping from China</div><div class="end">{SIG}</div></div>"""

SLIDES = [(s1, s1_css), (s2, s2_css), (s3, s3_css), (s4, s4_css), (s5, s5_css)]

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    rc = 0
    for i, (b, css) in enumerate(SLIDES, 1):
        tpl = os.path.join(TPL, f"{DATE}-en-coo-{i}.html")
        open(tpl, "w", encoding="utf-8").write(page(b, css))
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "render.py"), tpl,
                            os.path.join(OUT, f"{DATE}-certificate-of-origin-en-{i}.jpg"), "feed"])
        rc = rc or r.returncode
    sys.exit(rc)
