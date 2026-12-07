"""LinkWin daily carousel, 7 Dec 2026 — Yiwu dry port / Ningbo-Zhoushan sixth port zone hits 1 million TEU.

CREATIVE BRIEF
Concept name: "Inland Counterfoil" — a mid-warm tea-coloured rail-ticket /
  consignment counterfoil laid over a full-bleed daylight photograph of an
  inland railway container yard. Perforated ticket edge, teal rules, no
  rivets and no bolted berth-plate (that was 6 Dec "Pier Plate"). After
  limestone bolted notice (6 Dec), pale-horizon editorial (5 Dec) and
  mid-dark coke/rust staff (4 Dec).
Palette: tea #EDE3D0, cream #F7F1E6, ink #1B1914, china-teal #1C5C56,
  mute #6A6256, stub #245E58, seal red #AC3E33 on the seal only.
Type: Playfair Display 700 (EN/RU headlines) + Manrope 400/500/600 (EN body);
  Golos Text 400/600 (RU body); Vazirmatn 800/500 (FA); IBM Plex Sans Arabic
  700/400 (AR).
Imagery: photos/shangrao-railway-container-yard-2016-carousel.jpg (4:5 crop of photos/shangrao-railway-container-yard-2016.jpg) — inland railway
  container yard at Shangrao Railway Station, Jiangxi, 24 January 2016,
  N509FZ, CC BY-SA 4.0. Illustrative of an inland dry-port / rail yard in
  China; it is NOT Yiwu or Suxi and must be credited as illustrative.
  Object-positioned so the container stacks sit above the ticket and the
  ticket covers the foreground railing.
Logo: "Seal signature + echo" — seal red + ink wordmarks in the ticket
  footer; 5% ink echo cropped at the lower-end corner of the ticket.
Carousel order (random first = EN, from {EN, FA, AR} after RU of 6 Dec):
  EN → AR → FA → RU, plus an optional sources/CTA slide.
PRC compliance: official Xinhua (Ningbo Daily) report, 7 Dec 2026, on a
  commercial inland-port / rail-sea logistics milestone, plus inland-cost
  figures from the same reporting chain in Yiwu Shangbao, 5 Dec 2026.
  Strictly commercial and neutral. No geographic or political map, no flags,
  no territorial or sovereignty issues, no sanctions or trade-war framing,
  no leaders, religion or ethnic issues, no Israel-related content. Specific
  sea-lane names in the source (Red Sea, etc.) are omitted. The Shangrao
  photo is not presented as Yiwu. The 2,500 / 2,000 yuan figures are one
  shipper's inland bill as reported, not an official tariff.

FACTS (fetched 7 Dec 2026)
- Primary: Xinhua Zhejiang / Ningbo Daily, 7 Dec 2026 09:09:15
  http://zj.xinhuanet.com/20261207/9a91514ffe1741beb8fc8faad5ab8cfc/c.html
  Reporters: Lu Xinyan (卢昕炎), correspondent Lou Tianyu (楼天羽).
  By 30 Nov 2026, traffic through Ningbo-Zhoushan's "sixth port zone" this
  year exceeded 1 million TEU, +39.3% y/y, a historic high.
  The sixth port zone is in Yiwu, Jinhua: an inland dry port (无水港) of
  Ningbo-Zhoushan. Companies can complete customs clearance, space booking
  and container pickup in Yiwu.
  Road, rail and water run in parallel; transport time is shorter by several
  days versus highway-only (qualitative).
  Sea bookings +16% year to end-November.
  With customs, auto-sealing as fast as 18 seconds per box, sealing
  efficiency up about 80%; 24-hour clearance.
  Yiwu (Suxi) International Hub Port: first national rail-yard autonomous
  driving test area; remote gantry "one control six"; single train
  loading/unloading cut to under 2 hours; 8 scheduled rail-sea train pairs;
  since opening, hub handled over 370,000 TEU.
- Cost figures: Yiwu Shangbao / China Yiwu Net, 5 Dec 2026 11:48:41
  (interview 4 Dec with Yiwu Port Affairs; same correspondent Lou Tianyu)
  http://news.zgyww.cn/system/2026/12/05/010310795.shtml
  Zhejiang Kingston Supply Chain Group chairman Jin Xiaomin: for one 20-foot
  GP, combined domestic logistics, storage and customs from Yiwu to
  Ningbo-Zhoushan used to be about 2,500 yuan; via rail-sea intermodal,
  about 2,000 yuan; save about 500 yuan per box.
  Also summarised in English by cnboat, 4 Dec 2026, citing Ningbo-Zhoushan
  Port Group: https://www.cnboat.com/mobile/news/show.php?itemid=2780
- Solar Hijri: 7 Dec 2026 = 16 Azar 1405; 5 Dec 2026 = 14 Azar 1405;
  30 Nov 2026 = 9 Azar 1405.
- Language order: first language EN, then AR → FA → RU
  (uniform draw from {EN, FA, AR} after yesterday's RU; remaining three shuffled).
"""
import os, re, subprocess, sys, json
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature, echo

DATE, SLUG = "2026-12-07", "yiwu-dry-port"
ORDER = ["en", "ar", "fa", "ru"]
PHOTO = "../photos/shangrao-railway-container-yard-2016-carousel.jpg"

T = {
"en": dict(
    kicker="Inland logistics · Xinhua",
    date="7 December 2026",
    h="Yiwu's dry port just<br>passed one million TEU",
    deck="Ningbo-Zhoushan's inland “sixth port zone” lets shippers clear customs, book space and pick up boxes in Yiwu. By 30 November the corridor had set a record, Xinhua reported today.",
    d1="1M", d1u="TEU", d1l="record by 30 November",
    d2="+39.3%", d2u="year on year", d2l="through the Yiwu corridor",
    d3="≈2,000", d3u="yuan per 20ft inland", d3l="rail-sea, down from about 2,500",
    d4="18 s", d4u="auto-seal", d4l="24-hour clearance",
    tip="Compare rail-sea cost and time with trucking — customs and booking can be done in Yiwu, not only at the seaport.",
    src="Sources: Xinhua, 7 Dec 2026; Yiwu Shangbao, 5 Dec 2026 (cost figures). Photo: N509FZ, Shangrao railway container yard, 2016, <span style='white-space:nowrap'>CC BY-SA 4.0</span> (illustrative).",
),
"ar": dict(
    kicker="لوجستيات داخلية · شينخوا",
    date="7 ديسمبر 2026",
    h="ميناء ييوو الجاف يتجاوز<br>مليون حاوية نمطية",
    deck="«المنطقة المينائية السادسة» الداخلية لنينغبو-تشوشان تتيح التخليص والحجز واستلام الحاويات في ييوو. حتى 30 نوفمبر سجل الممر رقماً قياسياً، بحسب شينخوا اليوم.",
    d1="1M", d1u="حاوية نمطية", d1l="رقم قياسي حتى 30 نوفمبر",
    d2="+39.3%", d2u="سنوياً", d2l="عبر ممر ييوو",
    d3="≈2000 يوان", d3u="لحاوية 20 قدماً داخلياً", d3l="سكك-بحر، نزولاً من نحو 2500",
    d4="18 ث", d4u="ختم آلي", d4l="تخليص على مدار الساعة",
    tip="قارنوا تكلفة وزمن السكك-بحر مع الشاحنات — يمكن إنجاز الجمارك والحجز في ييوو، لا في الميناء الساحلي فقط.",
    src="المصدر: شينخوا، 7 ديسمبر 2026؛ صحيفة ييوو، 5 ديسمبر 2026 (أرقام التكلفة). الصورة: N509FZ، ساحة حاويات سكة شانغراو، 2016، <span dir='ltr' style='white-space:nowrap'>CC BY-SA 4.0</span> (توضيحية).",
),
"fa": dict(
    kicker="لجستیک داخلی · شین‌هوا",
    date="۱۶ آذر ۱۴۰۵",
    h="بندر خشک ییوو از<br>یک میلیون TEU گذشت",
    deck="«منطقهٔ بندری ششم» داخلی نینگبو–ژوشان امکان ترخیص، رزرو جا و تحویل کانتینر را در ییوو فراهم می‌کند. تا ۹ آذر این کریدور رکورد زد، به گزارش شین‌هوا امروز.",
    d1="۱ میلیون", d1u="TEU", d1l="رکورد تا ۹ آذر",
    d2="+۳۹٫۳٪", d2u="نسبت به سال قبل", d2l="از مسیر ییوو",
    d3="≈۲۰۰۰ یوان", d3u="هر ۲۰ فوت داخلی", d3l="ریل–دریا، پایین‌تر از حدود ۲۵۰۰",
    d4="۱۸ ثانیه", d4u="پلمپ خودکار", d4l="ترخیص شبانه‌روزی",
    tip="هزینه و زمان ریل–دریا را با جاده بسنجید؛ گمرک و رزرو را می‌توان در ییوو انجام داد، نه فقط در بندر ساحلی.",
    src="منبع: شین‌هوا، ۱۶ آذر ۱۴۰۵؛ روزنامهٔ ییوو، ۱۴ آذر ۱۴۰۵ (ارقام هزینه). عکس: N509FZ، بارانداز ریلی شانگراو، ۲۰۱۶، <span dir='ltr' style='white-space:nowrap'>CC BY-SA 4.0</span> (تصویر توضیحی).",
),
"ru": dict(
    kicker="Внутренняя логистика · Синьхуа",
    date="7 декабря 2026",
    h="Сухой порт Иу превысил<br>1 млн TEU",
    deck="Внутренний «шестой район» порта Нинбо–Чжоушань позволяет оформить таможню, бронирование и выдачу контейнеров в Иу. К 30 ноября коридор поставил рекорд, сообщило сегодня Синьхуа.",
    d1="1 млн", d1u="TEU", d1l="рекорд к 30 ноября",
    d2="+39,3\u00a0%".encode().decode("unicode_escape") if False else "+39,3 %",
    d2u="к прошлому году", d2l="по коридору Иу",
    d3="≈2 000", d3u="юаней за 20-футовый", d3l="ж/д — море, ранее около 2 500",
    d4="18 с", d4u="автопломба", d4l="круглосуточное оформление",
    tip="Сравните стоимость и срок схемы «железная дорога — море» с автоперевозкой — таможню и бронирование можно пройти в Иу, а не только в морском порту.",
    src="Источники: Синьхуа, 7 декабря 2026 г.; газета Иу, 5 декабря 2026 г. (оценки расходов). Фото: N509FZ, контейнерный двор ст. Шанжао, 2016, <span style='white-space:nowrap'>CC BY-SA 4.0</span> (иллюстрация).",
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
            out.append(re.sub(r"([A-Za-z0-9$.,–+%—¥\-]+)", r"<bdi>\1</bdi>", part))
    return "".join(out)

def html(lang, kind="slide"):
    t = {k: (bdi(v, lang, k) if isinstance(v, str) else v) for k, v in T[lang].items()}
    rtl = lang in ("fa", "ar")
    dire = "rtl" if rtl else "ltr"
    if lang == "fa":
        hf = "'Vazirmatn','Playfair Display',sans-serif"
        bf = "'Vazirmatn','Manrope',sans-serif"
        nf = "'Vazirmatn','Playfair Display',sans-serif"
        hsize, hlh, decksize, tipsize, nsize = "44px", "1.20", "20px", "19px", "52px"
    elif lang == "ar":
        hf = "'IBM Plex Sans Arabic','Playfair Display',sans-serif"
        bf = "'IBM Plex Sans Arabic','Manrope',sans-serif"
        nf = "'IBM Plex Sans Arabic','Playfair Display',sans-serif"
        hsize, hlh, decksize, tipsize, nsize = "40px", "1.26", "20px", "19px", "50px"
    elif lang == "ru":
        hf = "'Playfair Display','Golos Text',serif"
        bf = "'Golos Text','Manrope',sans-serif"
        nf = "'Playfair Display','Golos Text',serif"
        hsize, hlh, decksize, tipsize, nsize = "44px", "1.14", "20px", "19px", "54px"
    else:
        hf = "'Playfair Display','Manrope',serif"
        bf = "'Manrope',sans-serif"
        nf = "'Playfair Display','Manrope',serif"
        hsize, hlh, decksize, tipsize, nsize = "46px", "1.08", "20px", "19px", "58px"
    start, end = ("right", "left") if rtl else ("left", "right")
    return f"""<!DOCTYPE html>
<html lang="{lang}" dir="{dire}"><head><meta charset="utf-8">
<link rel="stylesheet" href="../brand/fonts.css">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1350px;background:#245E58;color:#1B1914;overflow:hidden}}
body{{font-family:{bf};position:relative}}
.photo{{position:absolute;inset:0;overflow:hidden}}
.photo img{{width:100%;height:100%;object-fit:cover;object-position:50% 0%;
  filter:contrast(1.05) saturate(1.04)}}
.photo .veil{{position:absolute;inset:0;
  background:linear-gradient(to bottom,rgba(16,22,24,.06) 0%,rgba(16,22,24,0) 28%,rgba(20,18,14,.2) 52%,rgba(16,14,12,.55) 100%)}}
.ticket{{position:absolute;left:40px;right:40px;bottom:32px;background:#EDE3D0;
  padding:22px 34px 14px;z-index:2;
  box-shadow:0 20px 44px rgba(8,7,6,.38), 0 0 0 1px rgba(27,25,20,.12);
  overflow:hidden}}
.ticket:before{{content:"";position:absolute;left:0;right:0;top:-8px;height:16px;
  background:radial-gradient(circle at 8px 8px,#245E58 6px,transparent 7px) 0 0 / 20px 16px;
  z-index:4}}
.rule{{position:absolute;top:18px;bottom:18px;width:3px;background:#1C5C56;opacity:.9}}
.rule.start{{ {start}:0 }}
.rule.end{{ {end}:0 }}
.mast{{display:flex;justify-content:space-between;align-items:baseline;gap:16px;margin:8px 0 10px}}
.k{{font:600 15px/1 {bf};letter-spacing:.12em;text-transform:uppercase;color:#1C5C56}}
[dir=rtl] .k{{letter-spacing:0;text-transform:none}}
.date{{font:500 15px/1 {bf};color:#6A6256}}
h1{{font:700 {hsize}/{hlh} {hf};color:#1B1914;letter-spacing:-0.02em;max-width:940px}}
[dir=rtl] h1{{letter-spacing:0}}
.deck{{margin-top:8px;font:400 {decksize}/1.38 {bf};color:#1B1914;max-width:940px}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:8px 12px;margin-top:14px}}
.cell{{background:rgba(247,241,230,.7);padding:9px 14px 8px;border-{start}:3px solid #1C5C56}}
.cell.feat{{background:#F7F1E6}}
.cell .n{{font:700 {nsize}/.9 {nf};color:#1B1914;letter-spacing:-0.03em}}
.cell.feat .n{{color:#1C5C56}}
[dir=rtl] .cell .n{{letter-spacing:0}}
.cell .u{{font:600 15px/1.15 {bf};color:#1C5C56;margin-top:2px}}
.cell .l{{font:400 13px/1.25 {bf};color:#6A6256;margin-top:1px}}
.tip{{margin-top:12px;padding-{start}:14px;border-{start}:3px solid #1C5C56;font:400 {tipsize}/1.35 {bf};color:#1B1914}}
.foot{{margin-top:12px;display:flex;align-items:flex-end;justify-content:space-between;gap:16px;padding-top:12px;
  border-top:1px dashed rgba(28,92,86,.35)}}
.foot .src{{font:400 12px/1.35 {bf};color:#6A6256;max-width:600px}}
.foot .end{{display:flex;align-items:center;gap:14px;flex:none}}
.foot .url{{font:600 16px/1 {bf};letter-spacing:.03em;color:#1B1914}}
[dir=rtl] .foot .url{{letter-spacing:0}}
.lw-sig{{--lw-sig-h:50px;--lw-ink:#1B1914;--lw-seal:#AC3E33}}
.lw-echo{{--lw-echo:#1B1914;--lw-echo-op:.05;--lw-echo-size:420px}}
{MARK_CSS}
</style></head>
<body>
<div class="photo"><img src="{PHOTO}" alt=""><div class="veil"></div></div>
<div class="ticket">
  {echo("left" if rtl else "right", "-80px", "-140px")}
  <div class="rule start"></div><div class="rule end"></div>
  <div class="mast"><span class="k">{t['kicker']}</span><span class="date">{t['date']}</span></div>
  <h1>{t['h']}</h1>
  <div class="deck">{t['deck']}</div>
  <div class="grid">
    <div class="cell feat"><div class="n">{t['d1']}</div><div class="u">{t['d1u']}</div><div class="l">{t['d1l']}</div></div>
    <div class="cell"><div class="n">{t['d2']}</div><div class="u">{t['d2u']}</div><div class="l">{t['d2l']}</div></div>
    <div class="cell"><div class="n">{t['d3']}</div><div class="u">{t['d3u']}</div><div class="l">{t['d3l']}</div></div>
    <div class="cell"><div class="n">{t['d4']}</div><div class="u">{t['d4u']}</div><div class="l">{t['d4l']}</div></div>
  </div>
  <div class="tip">{t['tip']}</div>
  <div class="foot"><div class="src">{t['src']}</div><div class="end"><span class="url">linkwinco.com</span>{signature()}</div></div>
</div>
</body></html>
"""

def html_sources():
    hf = "'Playfair Display','Manrope',serif"
    bf = "'Manrope',sans-serif"
    return f"""<!DOCTYPE html>
<html lang="en" dir="ltr"><head><meta charset="utf-8">
<link rel="stylesheet" href="../brand/fonts.css">
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{width:1080px;height:1350px;background:#245E58;color:#1B1914;overflow:hidden}}
body{{font-family:{bf};position:relative}}
.photo{{position:absolute;inset:0;overflow:hidden}}
.photo img{{width:100%;height:100%;object-fit:cover;object-position:50% 0%;
  filter:contrast(1.05) saturate(1.04)}}
.photo .veil{{position:absolute;inset:0;
  background:linear-gradient(to bottom,rgba(16,22,24,.06) 0%,rgba(16,22,24,0) 28%,rgba(20,18,14,.2) 52%,rgba(16,14,12,.55) 100%)}}
.ticket{{position:absolute;left:40px;right:40px;bottom:32px;background:#EDE3D0;
  padding:40px 40px 24px;z-index:2;
  box-shadow:0 20px 44px rgba(8,7,6,.38), 0 0 0 1px rgba(27,25,20,.12);
  overflow:hidden}}
.ticket:before{{content:"";position:absolute;left:0;right:0;top:-8px;height:16px;
  background:radial-gradient(circle at 8px 8px,#245E58 6px,transparent 7px) 0 0 / 20px 16px;
  z-index:4}}
.rule{{position:absolute;top:18px;bottom:18px;width:3px;background:#1C5C56}}
.rule.start{{left:0}} .rule.end{{right:0}}
.k{{font:600 15px/1 {bf};letter-spacing:.12em;text-transform:uppercase;color:#1C5C56;margin:8px 0 16px}}
h1{{font:700 48px/1.12 {hf};color:#1B1914;letter-spacing:-0.02em;max-width:900px}}
.deck{{margin-top:18px;font:400 22px/1.45 {bf};color:#1B1914;max-width:900px}}
.line{{margin-top:20px;font:400 20px/1.45 {bf};color:#1B1914;max-width:900px}}
.tip{{margin-top:22px;padding-left:14px;border-left:3px solid #1C5C56;font:400 20px/1.4 {bf};color:#1B1914}}
.foot{{margin-top:28px;display:flex;align-items:flex-end;justify-content:space-between;gap:18px;padding-top:16px;
  border-top:1px dashed rgba(28,92,86,.35)}}
.foot .src{{font:400 14px/1.45 {bf};color:#6A6256;max-width:640px}}
.foot .end{{display:flex;align-items:center;gap:14px;flex:none}}
.foot .url{{font:600 18px/1 {bf};letter-spacing:.03em;color:#1B1914}}
.lw-sig{{--lw-sig-h:54px;--lw-ink:#1B1914;--lw-seal:#AC3E33}}
.lw-echo{{--lw-echo:#1B1914;--lw-echo-op:.05;--lw-echo-size:420px}}
{MARK_CSS}
</style></head>
<body>
<div class="photo"><img src="{PHOTO}" alt=""><div class="veil"></div></div>
<div class="ticket">
  {echo("right", "-80px", "-140px")}
  <div class="rule start"></div><div class="rule end"></div>
  <div class="k">Sources · Photo credit</div>
  <h1>Xinhua, 7 December 2026</h1>
  <div class="deck">Ningbo-Zhoushan’s inland “sixth port zone” in Yiwu passed 1 million TEU by 30 November, up 39.3% year on year — a record. Shippers can clear customs, book space and pick up boxes in Yiwu. Auto-sealing can take 18 seconds, with 24-hour clearance.</div>
  <div class="line">Inland-cost figures: Yiwu Shangbao, 5 December 2026 — one shipper put the inland bill for a 20-foot box at about 2,000 yuan by rail-sea, down from about 2,500 yuan.</div>
  <div class="tip">Talk to LinkWin about a freight plan from China.</div>
  <div class="foot"><div class="src">Photo: N509FZ, inland railway container yard at Shangrao Railway Station, Jiangxi, 24 January 2016, CC BY-SA 4.0. Illustrative; not a photograph of Yiwu or Suxi.</div><div class="end"><span class="url">linkwinco.com</span>{signature()}</div></div>
</div>
</body></html>
"""

CAPTION = open(os.path.join(ROOT, "posts", DATE, "captions.md"), encoding="utf-8").read().strip()

def write_posts_json(image_names):
    base = f"https://raw.githubusercontent.com/aliteimourifar-boop/Linkwin-social/main/posts/{DATE}/"
    data = {
        "date": DATE,
        "slug": SLUG,
        "concept": "Inland Counterfoil",
        "order": ORDER,
        "first": ORDER[0],
        "caption": CAPTION,
        "slides": [
            {"lang": lang, "file": name, "image_url": base + name}
            for lang, name in zip(ORDER + ["src"], image_names)
        ],
    }
    path = os.path.join(ROOT, "posts", DATE, "posts.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")
    print("posts.json", len(CAPTION), "chars")

if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "posts", DATE), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "templates"), exist_ok=True)
    langs = [a for a in sys.argv[1:] if a in ("en","ar","fa","ru","src")] or (ORDER + ["src"])
    rc = 0
    names = []
    for item in langs:
        if item == "src":
            tpl = os.path.join(ROOT, "templates", f"{DATE}-{SLUG}-5-src.html")
            open(tpl, "w", encoding="utf-8").write(html_sources())
            out_name = f"{DATE}-{SLUG}-5-src.jpg"
            out = os.path.join(ROOT, "posts", DATE, out_name)
        else:
            tpl = os.path.join(ROOT, "templates", f"{DATE}-{SLUG}-{item}.html")
            open(tpl, "w", encoding="utf-8").write(html(item))
            n = ORDER.index(item) + 1
            out_name = f"{DATE}-{SLUG}-{n}-{item}.jpg"
            out = os.path.join(ROOT, "posts", DATE, out_name)
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "render.py"), tpl, out, "feed"])
        print(item, "->", out, "rc", r.returncode)
        rc = rc or r.returncode
        names.append(out_name)
    if rc == 0 and set(langs) >= set(ORDER + ["src"]):
        write_posts_json([
            f"{DATE}-{SLUG}-1-en.jpg",
            f"{DATE}-{SLUG}-2-ar.jpg",
            f"{DATE}-{SLUG}-3-fa.jpg",
            f"{DATE}-{SLUG}-4-ru.jpg",
            f"{DATE}-{SLUG}-5-src.jpg",
        ])
    sys.exit(rc)
