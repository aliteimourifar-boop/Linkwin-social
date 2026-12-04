"""LinkWin daily carousel, 4 Dec 2026 — iron ore port inventory (SMM).

CREATIVE BRIEF
Concept name: "Yard Staff" — a harbour measuring staff / silo sight-glass
  against an aerial iron-ore stockyard, the meniscus sitting on today's
  156.06 million-tonne reading. Photographic-industrial, not a certificate,
  docket, guilloché plate or mid-light folio.
Background tone: mid-dark (coke and rust), after dark note-green certificate
  (2 Dec), mid-warm slag docket (1 Dec) and mid-light ivory folio (30 Nov).
Palette: coke #171310, rust #C45A2A, chalk #F3EDE4, iron #8C3E2A,
  steel #B7B1A8, dust #C9B496, seal red on the seal only.
Type: Big Shoulders 800 (key numerals, all languages) + Sora 500/600 (EN);
  Oswald 600 + Golos Text (RU); Vazirmatn 900/500 (FA);
  IBM Plex Sans Arabic 700/400 (AR).
Imagery: photos/sishen-mine-stockyard-2008.jpg (Graeme Williams, CC BY-SA 2.0),
  illustrative of an iron-ore stockyard; not a Chinese port. Credited on-slide.
Logo: "Seal signature + echo" — chalk seal + chalk wordmarks in the footer;
  5% chalk echo cropped at the lower-end corner of the staff panel.
Carousel order (random first = RU, ≠ AR of 2 Dec; 3 Dec was skipped):
  RU → EN → FA → AR.
PRC compliance: commercial commodity inventory from recognised trade press
  (SMM, 4 Dec 2026). No price forecasts, no policy or "stimulus" language,
  no maps, no flags, no territorial issues, no sanctions or trade-war framing,
  no leaders, religion or ethnic issues. Photo is clearly credited as
  illustrative (Sishen Mine, South Africa), not as one of the 35 Chinese ports.

FACTS (fetched 4 Dec 2026)
- SMM English, 4 Dec 2026 11:03 GMT+8, "Iron Ore Port Inventory and Port
  Pick-up Volume on December 4, 2026", Liu Yongquan:
  https://news.metal.com/newscontent/SI6GT5BZRGKYGDSXS6PKDTVX2AJ7MYWHAWDZHJA-iron-ore-port-inventory-and-port-pick-up-volume-on-december-4-2026
- SMM English, 4 Dec 2026 17:36 GMT+8, daily review (same inventory figures;
  also DCE I2701 close 676 yuan/mt +0.30%, Qingdao spot ~+2 yuan/mt — reserved,
  not used on the slide to keep the piece to inventory and pick-up):
  https://news.metal.com/newscontent/4YSIEYEI4QZGKZYE5T636ROW6AQBHRK7N6HEXSA-smm-iron-ore-daily-review-ports-shift-to-inventory-buildup-of-261-million-mt-iron-ore-consolidates-at-highs
- As of 4 December 2026, iron ore inventory at 35 main ports nationwide
  (China) stood at 156.06 million mt, up 2.61 million mt week on week.
- Daily average port pick-up volume: 2.995 million mt, down 30,000 mt WoW.
- Imported-ore arrivals pulled back this period, but pick-up weakened in
  tandem, so port inventory was still accumulating.
- Tip (practical reading of the same figures, not a forecast): a slower
  arrival week is not the same as tighter supply — watch pick-up as well.
- Solar Hijri: 4 Dec 2026 = 13 Azar 1405.
"""
import os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature, echo

DATE, SLUG = "2026-12-04", "ore-ports"
ORDER = ["ru", "en", "fa", "ar"]
PHOTO = "../photos/sishen-mine-stockyard-2008.jpg"

FONT_FACE = """
@font-face{font-family:'Big Shoulders';src:url('../fonts/big-shoulders/BigShoulders-800.ttf') format('truetype');font-weight:800;font-style:normal;font-display:block}
@font-face{font-family:'Sora';src:url('../fonts/sora/Sora-VariableFont_wght.ttf') format('truetype');font-weight:100 800;font-style:normal;font-display:block}
"""

T = {
"en": dict(
    kicker="Commodities · SMM",
    date="4 December 2026",
    h="Iron ore stocks<br>build at the ports",
    deck="As of 4 December, inventory at 35 main ports in China stood at 156.06 million tonnes, up 2.61 million tonnes on the week. Daily pick-up eased to 2.995 million tonnes.",
    key="156.06",
    key_u="million t",
    key_l="35 main ports, 4 December",
    d1="+2.61",
    d1u="million t",
    d1l="week on week",
    d2="2.995",
    d2u="million t / day",
    d2l="average pick-up, −30,000 t",
    staff_top="160",
    staff_bot="150",
    tip="Arrivals of imported ore slowed, but so did pick-up — read the stock figure with both flows, not arrivals alone.",
    src="Source: SMM, 4 December 2026. Photo: Graeme Williams, Sishen Mine, CC BY-SA 2.0 (illustrative).",
),
"fa": dict(
    kicker="کالاها · اس‌ام‌ام",
    date="۱۳ آذر ۱۴۰۵",
    h="موجودی سنگ آهن<br>در بنادر بالا رفت",
    deck="تا ۱۳ آذر، موجودی سنگ آهن در ۳۵ بندر اصلی چین به ۱۵۶٫۰۶ میلیون تن رسید؛ ۲٫۶۱ میلیون تن بیشتر از هفتهٔ قبل. میانگین برداشت روزانه به ۲٫۹۹۵ میلیون تن کاهش یافت.",
    key="۱۵۶٫۰۶",
    key_u="میلیون تن",
    key_l="۳۵ بندر اصلی، ۱۳ آذر",
    d1="+۲٫۶۱",
    d1u="میلیون تن",
    d1l="نسبت به هفتهٔ قبل",
    d2="۲٫۹۹۵",
    d2u="میلیون تن در روز",
    d2l="برداشت روزانه، ۳۰ هزار تن کمتر",
    staff_top="۱۶۰",
    staff_bot="۱۵۰",
    tip="ورود محموله کند شد، اما برداشت از بندر هم کم شد — عدد موجودی را با هر دو جریان بخوانید، نه فقط با ورود کشتی.",
    src="منبع: اس‌ام‌ام، ۱۳ آذر ۱۴۰۵. عکس: گراهام ویلیامز، معدن سیشن، <span dir='ltr'>CC BY-SA 2.0</span> (تصویر تزیینی).",
),
"ru": dict(
    kicker="Сырьё · SMM",
    date="4 декабря 2026",
    h="Запасы руды<br>в портах снова растут",
    deck="На 4 декабря запасы железной руды в 35 основных портах Китая составили 156,06 млн т — на 2,61 млн т больше, чем неделей ранее. Среднесуточный вывоз с портов снизился до 2,995 млн т.",
    key="156,06",
    key_u="млн т",
    key_l="35 основных портов, 4 декабря",
    d1="+2,61",
    d1u="млн т",
    d1l="к предыдущей неделе",
    d2="2,995",
    d2u="млн т в сутки",
    d2l="средний вывоз, −30 тыс. т",
    staff_top="160",
    staff_bot="150",
    tip="Прибытий стало меньше, но вывоз с причала тоже ослаб — смотрите оба потока, а не только подход судов.",
    src="Источник: SMM, 4 декабря 2026 г. Фото: Грэм Уильямс, рудник Сишен, CC BY-SA 2.0 (иллюстрация).",
),
"ar": dict(
    kicker="السلع · إس إم إم",
    date="4 ديسمبر 2026",
    h="مخزون خام الحديد<br>يرتفع في الموانئ",
    deck="حتى 4 ديسمبر بلغ مخزون خام الحديد في 35 ميناءً رئيسياً في الصين 156.06 مليون طن، بزيادة 2.61 مليون طن عن الأسبوع السابق. ومتوسط السحب اليومي تراجع إلى 2.995 مليون طن.",
    key="156.06",
    key_u="مليون طن",
    key_l="35 ميناءً رئيسياً، 4 ديسمبر",
    d1="+2.61",
    d1u="مليون طن",
    d1l="عن الأسبوع السابق",
    d2="2.995",
    d2u="مليون طن/يوم",
    d2l="متوسط السحب، أقل بـ 30 ألف طن",
    staff_top="160",
    staff_bot="150",
    tip="تباطأ وصول الشحنات، لكن السحب من الميناء تراجع أيضاً — اقرأوا رقم المخزون مع التدفقين معاً، لا مع وصول السفن وحدها.",
    src="المصدر: إس إم إم، 4 ديسمبر 2026. الصورة: غرايم ويليامز، منجم سيشن، <span dir='ltr'>CC BY-SA 2.0</span> (للتوضيح).",
),
}

def bdi(s, lang, field=""):
    if field == "src":
        return s
    if lang != "ar":
        return s
    parts = re.split(r"(<[^>]+>)", s)
    out = []
    for part in parts:
        if part.startswith("<"):
            out.append(part)
        else:
            out.append(re.sub(r"([A-Za-z0-9$.,–+%—\-]+)", r"<bdi>\1</bdi>", part))
    return "".join(out)

def html(lang):
    t = {k: (bdi(v, lang, k) if isinstance(v, str) else v) for k, v in T[lang].items()}
    rtl = lang in ("fa", "ar")
    dire = "rtl" if rtl else "ltr"
    if lang == "fa":
        hf = "'Vazirmatn','Sora',sans-serif"
        bf = "'Vazirmatn','Sora',sans-serif"
        nf = "'Vazirmatn','Big Shoulders',sans-serif"
        hsize, hlh, decksize, tipsize, keysize = "58px", "1.16", "23px", "22px", "92px"
    elif lang == "ar":
        hf = "'IBM Plex Sans Arabic','Sora',sans-serif"
        bf = "'IBM Plex Sans Arabic','Sora',sans-serif"
        nf = "'IBM Plex Sans Arabic','Big Shoulders',sans-serif"
        hsize, hlh, decksize, tipsize, keysize = "54px", "1.22", "23px", "22px", "88px"
    elif lang == "ru":
        hf = "'Oswald','Sora',sans-serif"
        bf = "'Golos Text','Sora',sans-serif"
        nf = "'Big Shoulders','Oswald',sans-serif"
        hsize, hlh, decksize, tipsize, keysize = "62px", "1.08", "23px", "22px", "100px"
    else:
        hf = "'Sora',sans-serif"
        bf = "'Sora',sans-serif"
        nf = "'Big Shoulders','Sora',sans-serif"
        hsize, hlh, decksize, tipsize, keysize = "64px", "1.05", "23px", "22px", "100px"
    start, end = ("right", "left") if rtl else ("left", "right")
    # Fill of the 150–160 staff: 156.06 sits 60.6% up the scale
    fill = 60.6
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{dire}"><head><meta charset="utf-8">
<link rel="stylesheet" href="../brand/fonts.css">
<style>
{FONT_FACE}
html,body{{margin:0;padding:0;width:1080px;height:1350px;overflow:hidden;background:#171310;color:#F3EDE4}}
body{{font-family:{bf};-webkit-font-smoothing:antialiased;position:relative}}
.photo{{position:absolute;top:0;left:0;width:1080px;height:560px;overflow:hidden}}
.photo img{{width:1080px;height:560px;object-fit:cover;object-position:center 42%;display:block;filter:saturate(.85) contrast(1.05)}}
.photo .shade{{position:absolute;inset:0;background:linear-gradient(to bottom,rgba(23,19,16,.28) 0%,rgba(23,19,16,.08) 42%,rgba(23,19,16,.55) 78%,#171310 100%)}}
.frame{{position:absolute;inset:0;padding:70px 72px 52px;display:flex;flex-direction:column;z-index:1}}
.mast{{display:flex;justify-content:space-between;align-items:baseline;gap:24px;
  font:600 17px/1 {bf};letter-spacing:.14em;text-transform:uppercase;color:#F3EDE4}}
[dir=rtl] .mast{{letter-spacing:0;text-transform:none}}
.mast .date{{opacity:.92;letter-spacing:.08em}}
[dir=rtl] .mast .date{{letter-spacing:0}}
h1{{margin:430px 0 0;font:600 {hsize}/{hlh} {hf};letter-spacing:-0.03em;max-width:900px;color:#F3EDE4}}
[dir=rtl] h1{{letter-spacing:0;font-weight:800}}
.deck{{margin-top:18px;max-width:920px;font:400 {decksize}/1.4 {bf};color:#C9B496}}
.row{{margin-top:28px;display:flex;gap:28px;align-items:stretch}}
.staff{{flex:0 0 118px;position:relative;background:#1F1916;border:1px solid rgba(199,180,150,.28);
  display:flex;flex-direction:column;align-items:center;justify-content:flex-end;padding:14px 0 12px;min-height:318px}}
.staff .ticks{{position:absolute;inset:18px 0 18px;pointer-events:none}}
.staff .tick{{position:absolute;{end}:10px;width:18px;height:1px;background:rgba(243,237,228,.45)}}
.staff .tick.l{{width:28px;background:rgba(243,237,228,.7)}}
.staff .ticklab{{position:absolute;{start}:10px;font:600 13px/1 {nf};color:#B7B1A8;transform:translateY(-50%)}}
.staff .col{{position:relative;width:36px;height:270px;background:rgba(243,237,228,.06);border:1px solid rgba(243,237,228,.22);overflow:hidden}}
.staff .fill{{position:absolute;left:0;right:0;bottom:0;height:{fill}%;background:linear-gradient(to top,#8C3E2A,#C45A2A)}}
.staff .meniscus{{position:absolute;left:-6px;right:-6px;bottom:{fill}%;height:2px;background:#F3EDE4}}
.nums{{flex:1;display:flex;flex-direction:column;justify-content:space-between;min-width:0}}
.keyn{{font:800 {keysize}/.9 {nf};letter-spacing:-0.03em;color:#F3EDE4}}
[dir=rtl] .keyn{{letter-spacing:0;font-weight:800}}
.keyu{{margin-top:4px;font:600 22px/1.2 {bf};color:#C45A2A}}
.keyl{{margin-top:6px;font:400 18px/1.3 {bf};color:#B7B1A8}}
.chips{{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:18px}}
.chip{{background:rgba(243,237,228,.04);border-{start}:3px solid #C45A2A;padding:16px 18px 14px}}
.chip .n{{font:800 36px/1 {nf};color:#F3EDE4;letter-spacing:-0.02em}}
[dir=rtl] .chip .n{{letter-spacing:0}}
.chip .u{{font:600 16px/1.2 {bf};color:#C45A2A;margin-top:4px}}
.chip .l{{font:400 16px/1.3 {bf};color:#B7B1A8;margin-top:6px}}
.tip{{margin-top:26px;padding-{start}:18px;border-{start}:3px solid #C45A2A;font:400 {tipsize}/1.45 {bf};color:#F3EDE4;max-width:900px}}
.foot{{margin-top:auto;display:flex;align-items:flex-end;justify-content:space-between;gap:20px;padding-top:16px;
  border-top:1px solid rgba(199,180,150,.28)}}
.foot .src{{font:400 14px/1.45 {bf};color:#B7B1A8;max-width:620px}}
.foot .end{{display:flex;align-items:center;gap:16px;flex:none}}
.foot .url{{font:600 18px/1 {bf};letter-spacing:.04em;color:#F3EDE4}}
[dir=rtl] .foot .url{{letter-spacing:0}}
.lw-sig{{--lw-sig-h:52px;--lw-ink:#F3EDE4;--lw-seal:#AC3E33}}
.lw-echo{{--lw-echo:#F3EDE4;--lw-echo-op:.05;--lw-echo-size:430px}}
{MARK_CSS}
</style></head>
<body>
<div class="photo"><img src="{PHOTO}" alt=""><div class="shade"></div></div>
{echo("left" if rtl else "right", "40px", "-160px")}
<div class="frame">
  <div class="mast"><span class="k">{t['kicker']}</span><span class="date">{t['date']}</span></div>
  <h1>{t['h']}</h1>
  <div class="deck">{t['deck']}</div>
  <div class="row">
    <div class="staff" aria-hidden="true">
      <div class="ticks">
        <div class="tick l" style="bottom:calc(18px + 270px)"></div>
        <div class="ticklab" style="bottom:calc(18px + 270px)">{t['staff_top']}</div>
        <div class="tick" style="bottom:calc(18px + 202px)"></div>
        <div class="tick l" style="bottom:calc(18px + 135px)"></div>
        <div class="tick" style="bottom:calc(18px + 67px)"></div>
        <div class="tick l" style="bottom:18px"></div>
        <div class="ticklab" style="bottom:18px">{t['staff_bot']}</div>
      </div>
      <div class="col"><div class="fill"></div><div class="meniscus"></div></div>
    </div>
    <div class="nums">
      <div>
        <div class="keyn">{t['key']}</div>
        <div class="keyu">{t['key_u']}</div>
        <div class="keyl">{t['key_l']}</div>
      </div>
      <div class="chips">
        <div class="chip"><div class="n">{t['d1']}</div><div class="u">{t['d1u']}</div><div class="l">{t['d1l']}</div></div>
        <div class="chip"><div class="n">{t['d2']}</div><div class="u">{t['d2u']}</div><div class="l">{t['d2l']}</div></div>
      </div>
    </div>
  </div>
  <div class="tip">{t['tip']}</div>
  <div class="foot"><div class="src">{t['src']}</div><div class="end"><span class="url">linkwinco.com</span>{signature()}</div></div>
</div>
</body></html>
"""

if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "posts", DATE), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "templates"), exist_ok=True)
    langs = sys.argv[1:] or ORDER
    rc = 0
    for lang in langs:
        tpl = os.path.join(ROOT, "templates", f"{DATE}-{SLUG}-{lang}.html")
        open(tpl, "w", encoding="utf-8").write(html(lang))
        n = ORDER.index(lang) + 1
        out = os.path.join(ROOT, "posts", DATE, f"{DATE}-{SLUG}-{n}-{lang}.jpg")
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "render.py"), tpl, out, "feed"])
        print(lang, "->", out, "rc", r.returncode)
        rc = rc or r.returncode
    sys.exit(rc)
