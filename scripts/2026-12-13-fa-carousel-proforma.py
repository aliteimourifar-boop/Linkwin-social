"""LinkWin @linkwinco Persian carousel, 13 Dec 2026 — پیش‌فاکتور (Proforma Invoice): what to check before paying a deposit.

CREATIVE BRIEF
Concept "Ink Desk": deep petrol-ink page built around a real photograph of a signed contract and fountain pen
  (Blogtrepreneur, CC BY ۲.۰). Slide 1 = full-bleed photo under a petrol gradient, oversized Vazirmatn 900 hook.
  Slides 2–4 = ink page with a slim photo strip at the top, a right-aligned (RTL) numbered eyebrow, and content set as
  document "forms": a PI-vs-CI two-column ledger (slide 2), a 7-row checklist with square tick boxes (slide 3),
  three stacked clause cards + a brass-ruled tip (slide 4). Slide 5 = CTA over the photo, cropped to the signature line.
Palette: petrol ink #0E232B, deep #091A20, ivory #F2EBDD, brass #C9A45C, pale brass #E3C98E, mist #9FB3B5.
Type: Vazirmatn 400/600/800/900 throughout (Latin terms FOB/CIF/PI set in Vazirmatn Latin via unicode-bidi isolate).
Logo: tools/linkwin_mark.py signature, seal in brass-ivory tone on dark, integrated in the footer grid.

FACTS (sources fetched 13 Dec 2026, saved in posts/2026-12-13/sources/)
- PI = informal invoice / quotation by the seller to a prospective buyer; buyers often need it to apply for import and
  foreign-exchange approval; not a formal invoice, cannot be used for collection or negotiation; prices are estimates;
  commercial invoice is made again after the deal and shipment. Uses: quantified quotation, sales confirmation,
  voucher for import licence, FX permit and opening an L/C. Key items: commodity, quantity, price term (FOB/CFR/CIF —
  decides cost and risk sharing), shipment period, transport mode, payment terms, full bank details. For small deals the
  PI often serves as the agreement of basic contract terms, so clauses that may cause disputes should be listed and
  signed back by the buyer. If an L/C is opened on the PI, L/C terms should match the PI.
  (《外贸单证实务》, 金晓宸 主编, 机械工业出版社; Alibaba.com seller FAQ 16 Sep 2022.)
- A PI usually lacks complete commercial clauses: mostly name, quantity, payment, delivery time, unit price, total; no
  quality/quantity objection clauses and no claim time limit. CISG Art. 14: an offer must be sufficiently definite and show
  intent to be bound; whether a PI is an offer or an invitation depends on wording. A PI stating a validity period shows
  intent to be bound. Signed PI is not a complete sales contract. (上海翰策律师事务所, 10 May 2024.)
- CI is issued after shipment for the actual goods; basis for settlement and customs clearance; CI should match B/L and
  packing list. (Zoho Books CN, 15 Aug 2025.)
- Delivery terms should state the Incoterms rule together with named place and version year. (CargoMerger glossary.)
"""
import os, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from linkwin_mark import MARK_CSS, signature, echo

DATE = "2026-12-13"
OUT = os.path.join(ROOT, "posts", DATE, "carousel")
TPL = os.path.join(ROOT, "templates")
PHOTO = "../photos/legal-contract-signature-warm-blogtrepreneur.jpg"

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:1080px;height:1350px;overflow:hidden}
body{position:relative;background:#0E232B;color:#F2EBDD;font-family:'Vazirmatn',sans-serif;direction:rtl;
  -webkit-font-smoothing:antialiased;font-feature-settings:"ss01"}
.lat{unicode-bidi:isolate;direction:ltr;display:inline-block}
.mast{position:absolute;left:80px;right:80px;top:64px;display:flex;justify-content:space-between;align-items:center;
  font-size:24px;font-weight:600;color:#E3C98E;padding-bottom:20px;border-bottom:1px solid rgba(201,164,92,.38);z-index:3}
.mast .d{color:#9FB3B5;font-weight:400}
.eyebrow{display:flex;align-items:center;gap:18px;font-size:26px;font-weight:600;color:#C9A45C}
.eyebrow b{font-weight:800;font-size:30px;color:#0E232B;background:#C9A45C;width:54px;height:54px;border-radius:6px;
  display:flex;align-items:center;justify-content:center}
h2{font-weight:800;font-size:60px;line-height:1.3;margin-top:18px;color:#F2EBDD}
.foot{position:absolute;left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;align-items:flex-end;
  padding-top:24px;border-top:1px solid rgba(201,164,92,.30);z-index:3}
.foot .src{font-size:19px;line-height:1.55;color:#9FB3B5;max-width:640px;text-align:right}
.foot .end{display:flex;flex-direction:row-reverse;align-items:center;gap:26px}
.foot .url{font-size:24px;font-weight:600;color:#E3C98E;direction:ltr}
""" + MARK_CSS

def page(body, extra=""):
    return f"""<!doctype html><html lang="fa" dir="rtl"><head><meta charset="utf-8">
<link rel="stylesheet" href="../../brand/fonts.css"><style>{CSS}{extra}</style></head><body>{body}</body></html>"""

SIG = '<div style="--lw-seal:#E3C98E;--lw-ink:#F2EBDD;--lw-sig-h:54px">' + signature() + '</div>'

def mast(i):
    return f'<div class="mast"><span>راهنمای خرید از چین · اسناد معامله</span><span class="d">۲۲ آذر ۱۴۰۵&ensp;·&ensp;{"۰۱۲۳۴۵"[i]} / ۵</span></div>'

def foot(src):
    return f'<div class="foot"><div class="src">{src}</div><div class="end"><span class="url">linkwinco.com</span>{SIG}</div></div>'

# ---------------- slide 1 ----------------
s1_css = """
.hero{position:absolute;inset:0}
.hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:52% 45%;filter:saturate(.55) contrast(1.05) brightness(.92)}
.tint{position:absolute;inset:0;background:
  linear-gradient(180deg, rgba(9,26,32,.80) 0%, rgba(9,26,32,.35) 22%, rgba(14,35,43,.55) 46%, rgba(14,35,43,.94) 66%, #0E232B 82%)}
.block{position:absolute;right:80px;left:80px;top:400px;z-index:2}
.tag{display:inline-flex;align-items:center;gap:14px;font-size:27px;font-weight:600;color:#0E232B;background:#C9A45C;
  padding:8px 22px 10px;border-radius:4px}
h1{font-weight:900;font-size:92px;line-height:1.3;margin-top:34px;color:#F2EBDD;letter-spacing:0}
h1 em{font-style:normal;color:#E3C98E}
.sub{margin-top:26px;font-size:29px;line-height:1.6;color:#C9D6D5;font-weight:400;max-width:880px}
.swipe{position:absolute;left:80px;bottom:150px;font-size:24px;color:#9FB3B5;z-index:3}
"""
s1 = f"""<div class="hero"><img src="{PHOTO}"><div class="tint"></div></div>
{mast(1)}
<div class="block">
  <div class="tag">پیش‌فاکتور · <span class="lat">Proforma Invoice</span></div>
  <h1>قبل از واریز پیش‌پرداخت،<br>پیش‌فاکتور فروشنده<br>چینی را <em>خط‌به‌خط</em><br>چک کرده‌اید؟</h1>
  <p class="sub">پیش‌فاکتور معمولاً مبنای واریز بیعانه است، اما همیشه جای قرارداد کامل را نمی‌گیرد.</p>
</div>
<div class="foot"><div class="src">عکس: «Legal Contract &amp; Signature»، Blogtrepreneur، <span class="lat">CC BY ۲.۰</span> (ویکی‌مدیا کامنز)</div><div class="end"><span class="url">linkwinco.com</span>{SIG}</div></div>"""

# ---------------- slide 2 ----------------
strip = f'<div class="strip"><img src="{PHOTO}"></div>'
strip_css = """
.strip{position:absolute;left:0;right:0;top:0;height:150px;overflow:hidden}
.strip img{width:100%;height:100%;object-fit:cover;object-position:50% 70%;filter:saturate(.5) brightness(.55)}
.strip:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,35,43,.35),#0E232B)}
.mast{top:172px}
.body{position:absolute;left:80px;right:80px;top:262px;z-index:2}
"""
s2_css = strip_css + """
.ledger{margin-top:34px;border:1px solid rgba(201,164,92,.42);border-radius:10px;overflow:hidden}
.row{display:grid;grid-template-columns:230px 1fr 1fr;border-top:1px solid rgba(201,164,92,.22)}
.row:first-child{border-top:0}
.row>div{padding:14px 24px;font-size:26px;line-height:1.45}
.row .k{color:#9FB3B5;font-weight:600;font-size:26px;background:rgba(9,26,32,.55)}
.row .p{color:#F2EBDD;border-right:1px solid rgba(201,164,92,.22)}
.row .c{color:#F2EBDD;border-right:1px solid rgba(201,164,92,.22)}
.hd>div{font-weight:800;font-size:31px;padding-top:16px;padding-bottom:16px;background:rgba(201,164,92,.12)}
.hd .p{color:#E3C98E}.hd .c{color:#E3C98E}
.hd small{display:block;font-size:21px;font-weight:400;color:#9FB3B5;margin-top:4px;direction:ltr;text-align:right}
.note{margin-top:20px;font-size:26px;line-height:1.65;color:#C9D6D5;border-right:4px solid #C9A45C;padding-right:24px}
"""
s2 = f"""{strip}{mast(2)}
<div class="body">
  <div class="eyebrow"><b>۱</b><span>پیش‌فاکتور چیست و چه فرقی با فاکتور تجاری دارد؟</span></div>
  <h2>یکی پیشنهاد است، دیگری سند تسویه و ترخیص</h2>
  <div class="ledger">
    <div class="row hd"><div class="k"></div><div class="p">پیش‌فاکتور<small>PROFORMA INVOICE · PI</small></div><div class="c">فاکتور تجاری<small>COMMERCIAL INVOICE · CI</small></div></div>
    <div class="row"><div class="k">زمان صدور</div><div class="p">پیش از قطعی‌شدن معامله یا پیش از حمل</div><div class="c">پس از معامله و هنگام حمل کالا</div></div>
    <div class="row"><div class="k">کاربرد</div><div class="p">پیشنهاد قیمت و تأیید فروش؛ مبنای پیش‌پرداخت، مجوز واردات و گشایش اعتبار اسنادی</div><div class="c">مبنای تسویه حساب و ترخیص کالا از گمرک</div></div>
    <div class="row"><div class="k">ارقام</div><div class="p">برآوردی؛ قیمت‌ها تخمین فروشنده در آن زمان است</div><div class="c">مطابق کالای واقعاً حمل‌شده</div></div>
    <div class="row"><div class="k">وصول بانکی</div><div class="p">سند رسمی نیست و برای وصول یا معامله اسناد بانکی به کار نمی‌رود</div><div class="c">سند اصلی مجموعه اسناد حمل</div></div>
  </div>
  
</div>
{foot("منابع: کتاب «عملیات اسناد تجارت خارجی» (نشر صنعت ماشین چین)، راهنمای فروشندگان علی‌بابا (۲۰۲۲)، زوهو (۲۰۲۵)")}"""

# ---------------- slide 3 ----------------
s3_css = strip_css + """
.list{margin-top:30px;display:flex;flex-direction:column}
.it{display:grid;grid-template-columns:46px 300px 1fr;gap:22px;align-items:center;padding:14px 0;border-bottom:1px solid rgba(201,164,92,.22)}
.it:first-child{border-top:1px solid rgba(201,164,92,.22)}
.bx{width:38px;height:38px;border:2.5px solid #C9A45C;border-radius:6px;position:relative}
.bx:after{content:"";position:absolute;right:9px;top:4px;width:12px;height:21px;border:solid #E3C98E;border-width:0 4px 4px 0;transform:rotate(40deg)}
.it .t{font-size:32px;font-weight:800;color:#F2EBDD}
.it .d{font-size:26px;line-height:1.5;color:#C9D6D5}
"""
items = [
 ("نام و مشخصات کالا", "دقیقاً همان مدل، جنس و مشخصات فنی که توافق کرده‌اید"),
 ("تعداد", "با واحد شمارش روشن: عدد، کیلوگرم، متر یا کارتن"),
 ("ترم قیمت", "<span class='lat'>FOB</span>، <span class='lat'>CFR</span> یا <span class='lat'>CIF</span>، همراه با نام محل و سال نسخه اینکوترمز"),
 ("زمان حمل", "تاریخی که کالا باید آماده و حمل شود"),
 ("روش حمل", "دریایی، ریلی یا هوایی"),
 ("شرایط پرداخت", "درصد پیش‌پرداخت و مانده، و زمان پرداخت هر کدام"),
 ("اطلاعات کامل بانکی", "نام صاحب حساب، بانک و شماره حساب؛ پیش از واریز با خود تأمین‌کننده تطبیق دهید"),
]
s3 = f"""{strip}{mast(3)}
<div class="body">
  <div class="eyebrow"><b>۲</b><span>چک‌لیست پیش‌فاکتور</span></div>
  <h2>هفت موردی که باید روی پیش‌فاکتور روشن باشد</h2>
  <div class="list">{''.join(f'<div class="it"><div class="bx"></div><div class="t">{a}</div><div class="d">{b}</div></div>' for a,b in items)}</div>
</div>
{foot("منابع: «عملیات اسناد تجارت خارجی» (نشر صنعت ماشین چین)، راهنمای فروشندگان علی‌بابا (۲۰۲۲)؛ ذکر محل و سال نسخه اینکوترمز: کارگو مرجر")}"""

# ---------------- slide 4 ----------------
s4_css = strip_css + """
.cards{margin-top:30px;display:flex;flex-direction:column;gap:16px}
.card{display:grid;grid-template-columns:1fr;gap:0;align-items:start;background:rgba(242,235,221,.045);
  border:1px solid rgba(201,164,92,.28);border-radius:10px;padding:16px 28px}
.card{position:relative}
.card .n{position:absolute;left:30px;top:20px;font-weight:900;font-size:54px;line-height:1;color:rgba(201,164,92,.55)}
.card h3{font-size:36px;font-weight:800;color:#E3C98E;line-height:1.4}
.card p{margin-top:6px;font-size:26px;line-height:1.5;color:#DCE3E0}
.tip{margin-top:18px;padding:16px 26px;border-right:4px solid #C9A45C;background:rgba(201,164,92,.09);font-size:27px;line-height:1.65;color:#F2EBDD}
"""
s4 = f"""{strip}{mast(4)}
<div class="body">
  <div class="eyebrow"><b>۳</b><span>پیش‌فاکتور و قرارداد</span></div>
  <h2>پیش‌فاکتور امضاشده همیشه قرارداد کامل نیست</h2>
  <div class="cards">
    <div class="card"><div class="n">۱</div><div><h3>بند کیفیت معمولاً غایب است</h3><p>پیش‌فاکتور اغلب فقط نام کالا، تعداد، پرداخت، زمان تحویل و قیمت را دارد و شروط اعتراض به کیفیت و مهلت مطالبه خسارت ندارد.</p></div></div>
    <div class="card"><div class="n">۲</div><div><h3>اعتبار پیشنهاد را ببینید</h3><p>اینکه پیش‌فاکتور «ایجاب» الزام‌آور باشد یا فقط دعوت به معامله، به متن آن بستگی دارد؛ ذکر مهلت اعتبار نشانه قصد تعهد است.</p></div></div>
    <div class="card"><div class="n">۳</div><div><h3>برای سفارش بزرگ قرارداد ببندید</h3><p>پیش‌فاکتور امضاشده قرارداد فروش کاملی نیست؛ برای بستن رابطه قراردادی، قرارداد تجاری با بندهای کامل توصیه می‌شود.</p></div></div>
  </div>
  <div class="tip">اگر اعتبار اسنادی بر پایه پیش‌فاکتور گشایش می‌شود، شرایطش باید با پیش‌فاکتور یکسان باشد.</div>
</div>
{foot("منابع: مقاله «پیش‌فاکتور در تجارت بین‌الملل»، دفتر حقوقی هان‌تسه شانگهای (۲۰۲۴)، بر پایه ماده ۱۴ کنوانسیون وین؛ «عملیات اسناد تجارت خارجی»")}"""

# ---------------- slide 5 ----------------
s5_css = """
.hero{position:absolute;inset:0}
.hero img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:60% 62%;filter:saturate(.5) contrast(1.05) brightness(.8)}
.tint{position:absolute;inset:0;background:linear-gradient(180deg, rgba(9,26,32,.88) 0%, rgba(14,35,43,.80) 45%, rgba(14,35,43,.95) 100%)}
.body{position:absolute;left:80px;right:80px;top:190px;z-index:2}
.kicker{font-size:27px;font-weight:600;color:#C9A45C}
h2.big{font-weight:900;font-size:78px;line-height:1.32;margin-top:18px}
.cta{margin-top:54px;display:flex;flex-direction:column;gap:22px}
.c{display:grid;grid-template-columns:150px 1fr;align-items:center;gap:26px;padding:24px 30px;border:1px solid rgba(201,164,92,.40);
  border-radius:10px;background:rgba(9,26,32,.55)}
.c b{font-size:34px;font-weight:800;color:#0E232B;background:#C9A45C;border-radius:6px;text-align:center;padding:8px 0 10px}
.c span{font-size:33px;font-weight:600;color:#F2EBDD;line-height:1.45}
.urlbig{margin-top:56px;font-size:52px;font-weight:800;color:#E3C98E;direction:ltr;text-align:right}
"""
s5 = f"""<div class="hero"><img src="{PHOTO}"><div class="tint"></div></div>
{echo("left", "-160px", "-140px")}
{mast(5)}
<div class="body">
  <div class="kicker">برای سفارش بعدی نگه دارید</div>
  <h2 class="big">پیش‌فاکتور بعدی را<br>با این چک‌لیست بررسی کنید</h2>
  <div class="cta">
    <div class="c"><b>ذخیره</b><span>این چک‌لیست را برای پیش‌فاکتور بعدی ذخیره کنید</span></div>
    <div class="c"><b>ارسال</b><span>برای همکار یا مسئول خریدتان بفرستید</span></div>
    <div class="c"><b>دایرکت</b><span>نام کالا و ترم قیمت پیشنهادی را در دایرکت بنویسید</span></div>
  </div>
  <div class="urlbig">linkwinco.com</div>
</div>
<div class="foot"><div class="src">لینک‌وین تریدینگ · تأمین و حمل کالا از چین</div><div class="end">{SIG}</div></div>"""

SLIDES = [(s1, s1_css), (s2, s2_css), (s3, s3_css), (s4, s4_css), (s5, s5_css)]

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    rc = 0
    for i, (b, css) in enumerate(SLIDES, 1):
        tpl = os.path.join(TPL, f"{DATE}-fa-proforma-{i}.html")
        open(tpl, "w", encoding="utf-8").write(page(b, css))
        r = subprocess.run([sys.executable, os.path.join(ROOT, "tools", "render.py"), tpl,
                            os.path.join(OUT, f"{DATE}-proforma-invoice-fa-{i}.jpg"), "feed"])
        rc = rc or r.returncode
    sys.exit(rc)
