"""LinkWin daily carousel, 30 Nov 2026 — China–ASEAN FTA 3.0 takes effect tomorrow.

CREATIVE BRIEF
Concept name: "Lancang Crossing" — an editorial folio laid over a full-bleed photograph of the
  China–Laos Railway bridge across the Lancang River at Jinghong: a quiet, mid-light landscape
  as the visual metaphor for China–ASEAN connectivity, with a cream protocol sheet carrying
  the 1 December date, a copper "3.0", the GACC trade figure and four cooperation chips.
Background tone: mid-light photographic (jade river, late-morning sky) after sea-fog analyst
  page (29 Nov), midnight-indigo diagram (28 Nov) and turquoise ledger (27 Nov).
Palette: ivory #F3EDE2, deep teal ink #132A28, copper #C47A3A, jade #2F6A62, mist #D5E3DE, muted #5E736F.
  Seal red unused; seal is copper on the folio.
Type: Cormorant Garamond 700 headline + IBM Plex Sans (EN/RU); Noto Naskh Arabic 700 + Vazirmatn (FA);
  Noto Naskh Arabic 700 + IBM Plex Sans Arabic (AR).
Imagery: photos/jinghong-lancang-bridge-2025.jpg (Yumeto, CC BY-SA 4.0, Wikimedia Commons,
  26 Dec 2025; China–Laos Railway bridge over the Lancang, Jinghong, Yunnan).
Logo: "Seal signature + echo" — copper seal + teal wordmarks in the folio footer; 5% ivory echo
  cropped by the folio's top-end corner.
Carousel order (random first = EN, ≠ RU of 29 Nov): EN → FA → AR → RU.
PRC compliance: commercial and neutral; official Xinhua/MOFCOM/CNR/GACC figures only; no leaders,
  no maps, no flags, no US/EU comparison, no trade-war or sanctions framing. Photo is a railway
  bridge inside Jinghong, Yunnan — no border imagery.

FACTS (fetched 30 Nov 2026)
- Xinhua, 16 Nov 2026 (english.news.cn): China–ASEAN FTA 3.0 Upgrade Protocol enters into force on 1 Dec 2026.
- MOFCOM International Department Q&A, 16 Nov 2026 (mofcom.gov.cn): announced the same day at the
  China–ASEAN leaders' meeting (do not name leaders in the post); 1.0 completed 2010, zero tariffs on
  overall more than 90% of products; 2.0 signed 2015, fully in force 2019; 3.0 talks started Nov 2022,
  completed May 2025, signed Oct 2025; extends to digital, green, standards, supply chains.
  China has been ASEAN's largest trading partner for 17 consecutive years; ASEAN has been China's
  largest for 6 consecutive years. 2025 bilateral trade exceeded US$1 trillion, 18 times the 2002 level.
  Protocol does not itself add new market-access / tariff preferences; focuses on rules and facilitation.
  Digital: single window, e-invoice, e-payment, e-B/L, AI, logistics/digital infrastructure.
  Green: 8 priority areas incl. NEV and photovoltaics.
  Standards: may reference each other's standards when no international standard exists; mutual
  recognition of conformity assessment; priority NEV and electrical/electronic products.
  Supply chain: first standalone chapter; multimodal transport, sustainable ports.
  Customs: smart customs; example of 24-hour "always-open" / one submission, one inspection, one release.
  Regional market of nearly 2.1 billion people.
- CNR (中国之声 / 央广网), 30 Nov 2026: the protocol will formally take effect on 1 December;
  repeats the 17-year / 6-year partner figures and the digital/green/standards/supply-chain scope.
- GACC Jan–Oct 2026, cited by China News (10 Nov 2026) and The Paper 政务 (12 Nov 2026):
  China–ASEAN goods trade 7.68 trillion yuan, +24.2% y/y; exports 4.85 tn (+25%); imports 2.83 tn (+22.7%);
  17.1% of China's total trade. USD: US$1.12 trillion, +29.6%. (Use the yuan figure + 24.2% as the key number.)
"""
import os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature, echo

DATE, SLUG = "2026-11-30", "fta-30"
ORDER = ["en", "fa", "ar", "ru"]
PHOTO = "../photos/jinghong-lancang-bridge-2025.jpg"
NB = "\u00a0"

T = {
"en": dict(
    kicker="China–ASEAN · FTA 3.0",
    date="1 December 2026",
    h="China–ASEAN FTA 3.0<br>takes effect",
    mark="3.0",
    num="7.68 tn yuan",
    numl="Goods trade, January–October 2026",
    numsub="+24.2% · China Customs (GACC)",
    chips=["Digital", "Green", "Standards", "Supply chains"],
    deck="The upgrade adds rules on digital trade, the green economy, standards and supply chains — not a new round of tariff cuts.",
    tip="Existing FTA tariff preferences still need a valid certificate of origin.",
    src="Sources: Xinhua & MOFCOM, 16 Nov 2026; CNR, 30 Nov 2026; GACC via China News, 10 Nov 2026. Photo: Yumeto, CC BY-SA 4.0, China–Laos Railway bridge, Jinghong.",
),
"fa": dict(
    kicker="چین–آسه‌آن · توافق تجارت آزاد ۳٫۰",
    date="۱۰ آذر ۱۴۰۵",
    h="نسخه ۳٫۰ توافق چین و آسه‌آن اجرا می‌شود",
    mark="۳٫۰",
    num="۷٫۶۸ تریلیون یوان",
    numl="تجارت کالایی، ژانویه تا اکتبر ۲۰۲۶",
    numsub="رشد ۲۴٫۲٪ · گمرک چین (<bdi dir=ltr>GACC</bdi>)",
    chips=["دیجیتال", "سبز", "استانداردها", "زنجیره تأمین"],
    deck="این ارتقا قواعد تجارت دیجیتال، اقتصاد سبز، استانداردها و زنجیره تأمین را می‌افزاید؛ دور جدید کاهش تعرفه نیست.",
    tip="برای نرخ‌های ترجیحی توافق، همچنان گواهی مبدأ معتبر لازم است.",
    src="منابع: شین‌هوا و وزارت بازرگانی چین، ۱۶ نوامبر ۲۰۲۶؛ رادیو ملی چین، ۳۰ نوامبر ۲۰۲۶؛ گمرک چین به نقل از چین نیوز، ۱۰ نوامبر ۲۰۲۶. عکس: <bdi dir=ltr>Yumeto, CC BY-SA 4.0</bdi>، پل راه‌آهن چین–لائوس، جینگ‌هونگ.",
),
"ar": dict(
    kicker="الصين–آسيان · اتفاق التجارة الحرة 3.0",
    date="1 ديسمبر 2026",
    h="اتفاق الصين–آسيان 3.0 يدخل حيز التنفيذ",
    mark="3.0",
    num="<bdi dir=ltr>7.68</bdi> تريليون يوان",
    numl="تجارة السلع، يناير–أكتوبر <bdi dir=ltr>2026</bdi>",
    numsub="<bdi dir=ltr>+24.2%</bdi> · الجمارك الصينية (<bdi dir=ltr>GACC</bdi>)",
    chips=["رقمي", "أخضر", "المعايير", "سلاسل الإمداد"],
    deck="الترقية تضيف قواعد للتجارة الرقمية والاقتصاد الأخضر والمعايير وسلاسل الإمداد، وليست جولة جديدة لخفض الرسوم.",
    tip="الأسعار التفضيلية القائمة ما زالت تتطلب شهادة منشأ سارية.",
    src="المصادر: شينخوا ووزارة التجارة الصينية، <bdi dir=ltr>16</bdi> نوفمبر <bdi dir=ltr>2026</bdi>؛ الإذاعة الوطنية الصينية، <bdi dir=ltr>30</bdi> نوفمبر؛ الجمارك الصينية عبر تشاينا نيوز، <bdi dir=ltr>10</bdi> نوفمبر. الصورة: <bdi dir=ltr>Yumeto, CC BY-SA 4.0</bdi>، جسر سكة حديد الصين–لاوس، جينغهونغ.",
),
"ru": dict(
    kicker="Китай–АСЕАН · ЗСТ 3.0",
    date="1 декабря 2026",
    h="ЗСТ Китай–АСЕАН 3.0 вступает в силу",
    mark="3.0",
    num=f"7,68{NB}трлн{NB}юаней",
    numl="Товарооборот, январь–октябрь 2026",
    numsub=f"+24,2{NB}% · таможня КНР (GACC)",
    chips=["Цифровая торговля", "Зелёная экономика", "Стандарты", "Цепочки поставок"],
    deck="Обновление добавляет правила в цифровой торговле, зелёной экономике, стандартах и цепочках поставок — это не новый раунд снижения пошлин.",
    tip="Для действующих преференциальных ставок по-прежнему нужен сертификат происхождения.",
    src="Источники: Синьхуа и Минкоммерции КНР, 16.11.2026; CNR, 30.11.2026; GACC через «Чайна Ньюс», 10.11.2026. Фото: Yumeto, CC BY-SA 4.0, мост ж/д Китай–Лаос, Цзинхун.",
),
}


def html(lang):
    t = T[lang]
    rtl = lang in ("fa", "ar")
    dire = "rtl" if rtl else "ltr"
    if lang == "fa":
        hf = "'Noto Naskh Arabic','Cormorant Garamond',serif"
        bf = "'Vazirmatn','IBM Plex Sans',sans-serif"
        nf = bf
        hsize, hlh, dsize, tsize = "58px", "1.22", "26px", "22px"
    elif lang == "ar":
        hf = "'Noto Naskh Arabic','Cormorant Garamond',serif"
        bf = "'IBM Plex Sans Arabic','IBM Plex Sans',sans-serif"
        nf = bf
        hsize, hlh, dsize, tsize = "56px", "1.25", "26px", "22px"
    else:
        hf = "'Cormorant Garamond',serif"
        bf = "'IBM Plex Sans',sans-serif"
        nf = hf
        hsize, hlh, dsize, tsize = "62px", "1.08", "24px", "22px"
    chips = "".join(f"<span>{c}</span>" for c in t["chips"])
    start, end = ("right", "left") if rtl else ("left", "right")
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{dire}"><head><meta charset="utf-8">
<link rel="stylesheet" href="../brand/fonts.css">
<style>
html,body{{margin:0;padding:0;width:1080px;height:1350px;overflow:hidden;background:#F3EDE2;color:#132A28}}
body{{font-family:{bf};-webkit-font-smoothing:antialiased}}
.photo{{position:absolute;top:0;left:0;right:0;height:640px;overflow:hidden}}
.photo img{{width:100%;height:810px;object-fit:cover;object-position:center 28%;display:block;margin-top:-40px}}
.photo:after{{content:"";position:absolute;left:0;right:0;bottom:0;height:220px;
  background:linear-gradient(to top, #F3EDE2 0%, rgba(243,237,226,.92) 28%, rgba(243,237,226,0) 100%)}}
.mast{{position:absolute;top:0;left:0;right:0;z-index:2;display:flex;justify-content:space-between;align-items:center;
  padding:48px 72px 0;color:#F3EDE2;font:500 18px/1 {bf};letter-spacing:.06em;text-transform:uppercase;
  text-shadow:0 1px 12px rgba(19,42,40,.35)}}
[dir=rtl] .mast{{letter-spacing:0;text-transform:none;font-weight:600}}
.folio{{position:absolute;top:560px;left:0;right:0;bottom:0;padding:0 72px 48px;display:flex;flex-direction:column;
  z-index:1;overflow:hidden}}
.mark{{position:absolute;top:36px;{end}:72px;font:700 120px/1 {nf};color:rgba(196,122,58,.18);letter-spacing:-0.04em;
  pointer-events:none;user-select:none}}
[dir=rtl] .mark{{letter-spacing:0}}
h1{{margin:8px 0 0;font:700 {hsize}/{hlh} {hf};max-width:820px;position:relative;z-index:1}}
.key{{display:flex;align-items:flex-end;gap:28px;margin-top:28px;position:relative;z-index:1}}
.num{{font:700 64px/0.95 {nf};color:#C47A3A;letter-spacing:-0.02em;white-space:nowrap}}
[dir=rtl] .num{{letter-spacing:0}}
.kl{{font:500 20px/1.35 {bf};padding-bottom:6px}}
.kl small{{display:block;margin-top:4px;font:500 16px/1.3 {bf};color:#5E736F}}
.chips{{display:flex;flex-wrap:wrap;gap:10px;margin-top:28px;position:relative;z-index:1}}
.chips span{{font:600 16px/1 {bf};padding:10px 16px;border:1px solid rgba(47,106,98,.28);border-radius:999px;color:#2F6A62;
  background:rgba(213,227,222,.45)}}
.deck{{margin-top:26px;font:400 {dsize}/1.45 {bf};max-width:900px;position:relative;z-index:1}}
.tip{{margin-top:22px;padding-{start}:20px;border-{start}:4px solid #C47A3A;font:500 {tsize}/1.45 {bf};position:relative;z-index:1}}
.foot{{margin-top:auto;display:flex;align-items:flex-end;justify-content:space-between;gap:28px;padding-top:18px;
  border-top:1px solid rgba(19,42,40,.12);position:relative;z-index:1}}
.foot .src{{font:400 13px/1.45 {bf};color:#5E736F;max-width:580px}}
.foot .end{{display:flex;align-items:center;gap:20px;flex:none}}
.foot .url{{font:600 20px/1 'IBM Plex Sans',sans-serif;letter-spacing:.02em;color:#132A28}}
.lw-sig{{--lw-sig-h:54px;--lw-ink:#132A28;--lw-seal:#C47A3A}}
.lw-echo{{--lw-echo:#132A28;--lw-echo-op:.05;--lw-echo-size:420px}}
__MARKCSS__
</style></head>
<body>
<div class="photo"><img src="{PHOTO}" alt=""></div>
<div class="mast"><span class="k">{t['kicker']}</span><span>{t['date']}</span></div>
<div class="folio">
  {echo("left" if rtl else "right", "-80px", "-140px")}
  <div class="mark">{t['mark']}</div>
  <h1>{t['h']}</h1>
  <div class="key"><div class="num">{t['num']}</div><div class="kl">{t['numl']}<small>{t['numsub']}</small></div></div>
  <div class="chips">{chips}</div>
  <div class="deck">{t['deck']}</div>
  <div class="tip">{t['tip']}</div>
  <div class="foot"><div class="src">{t['src']}</div><div class="end"><span class="url">linkwinco.com</span>{signature()}</div></div>
</div>
</body></html>""".replace("__MARKCSS__", MARK_CSS)


if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "posts", DATE), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "templates"), exist_ok=True)
    langs = sys.argv[1:] or ORDER
    for lang in langs:
        tpl = os.path.join(ROOT, "templates", f"{DATE}-{SLUG}-{lang}.html")
        open(tpl, "w", encoding="utf-8").write(html(lang))
        n = ORDER.index(lang) + 1
        out = os.path.join(ROOT, "posts", DATE, f"{DATE}-{SLUG}-{n}-{lang}.jpg")
        subprocess.run([sys.executable, os.path.join(ROOT, "tools", "render.py"), tpl, out, "feed"], check=False)
