import re

p = '/downloads/gh-pages/src.html'
s = open(p, encoding='utf-8').read()

new_style = """
*{box-sizing:border-box}
:root{
  --navy:#050b1a; --navy2:#08152e; --navy3:#0d2140;
  --gold:#f5c46a; --gold2:#fde3b2; --gold3:#e0a33c;
  --teal:#2ec4b6; --cream:#f3ead9; --muted:#b9b0a3;
  --line:rgba(245,196,106,.22); --card:rgba(255,255,255,.045);
}
html,body{margin:0;background:#03060f;color:var(--cream);
  font-family:"Cairo","Segoe UI",Tahoma,system-ui,sans-serif;font-weight:500;font-size:16px;line-height:1.85;
  -webkit-font-smoothing:antialiased}
body{background:
  radial-gradient(1100px 520px at 50% -140px, rgba(245,196,106,.20), rgba(245,196,106,0) 62%),
  radial-gradient(700px 400px at 88% 8%, rgba(46,196,182,.12), rgba(46,196,182,0) 60%),
  linear-gradient(180deg,#050b1a 0%,#04091a 45%,#03060f 100%);
  background-attachment:fixed}
.card{max-width:1040px;margin:0 auto;padding:24px;position:relative}
.card::before{content:"";position:fixed;inset:0;pointer-events:none;opacity:.5;z-index:0;
  background-image:
    radial-gradient(circle at 12% 18%, rgba(253,227,178,.10) 0 1.2px, transparent 1.3px),
    radial-gradient(circle at 78% 42%, rgba(253,227,178,.08) 0 1px, transparent 1.1px),
    radial-gradient(circle at 42% 82%, rgba(46,196,182,.10) 0 1px, transparent 1.1px);
  background-size:220px 220px, 260px 260px, 300px 300px}
.card>*{position:relative;z-index:1}
.hero{background:
  radial-gradient(680px 300px at 50% 0%, rgba(245,196,106,.22), rgba(245,196,106,0) 70%),
  linear-gradient(180deg,#071228 0%,#050d1e 100%);
  color:#fff;text-align:center;padding:44px 24px 40px;margin:0 0 30px;
  border:1px solid var(--line);border-radius:24px;position:relative;overflow:hidden}
.hero::after{content:"";position:absolute;inset:auto -10% -60px -10%;height:130px;
  background:radial-gradient(closest-side, rgba(245,196,106,.30), rgba(245,196,106,0) 70%)}
.logo{display:block;width:106px;height:106px;margin:0 auto 18px;border-radius:26px;background:#f6efe2;
  box-shadow:0 10px 30px rgba(245,196,106,.22)}
h1.title{font-size:clamp(28px,6vw,42px);font-weight:900;line-height:1.3;letter-spacing:-.4px;margin:0 0 10px;
  color:#fff;text-shadow:0 2px 24px rgba(245,196,106,.28)}
.tag{font-size:15px;line-height:1.95;font-weight:500;color:#e7dcc8;max-width:370px;margin:0 auto}
.kw{color:var(--gold);font-weight:700}
.cta{margin-top:24px}
.nav{display:flex;flex-wrap:wrap;justify-content:center;gap:10px;margin:0 0 10px}
.nav a{display:inline-flex;align-items:center;min-height:42px;padding:0 20px;border:1px solid var(--line);
  border-radius:999px;color:var(--gold2);font-size:14px;font-weight:600;text-decoration:none;
  background:rgba(255,255,255,.03)}
.nav a:hover{border-color:var(--gold);color:#fff;background:rgba(245,196,106,.10)}
.glabel{margin:32px 0 6px;font-size:12px;font-weight:600;letter-spacing:.6px;color:var(--gold3)}
.ghead{margin:0 0 16px;font-size:clamp(20px,4.4vw,26px);font-weight:900;line-height:1.35;color:#fff}
.stages{display:grid;grid-template-columns:1fr;gap:16px}
.stage{border:1px solid var(--line);border-radius:20px;padding:16px;background:var(--card);
  box-shadow:0 8px 28px rgba(0,0,0,.35)}
.stage:hover{border-color:rgba(245,196,106,.45)}
.sname{margin:0 0 12px;font-size:17px;font-weight:700;line-height:1.4;color:#fff}
.sbody{display:grid;grid-template-columns:118px 1fr;gap:14px;align-items:start}
.cover{border-radius:12px;overflow:hidden;border:1px solid rgba(245,196,106,.25);background:#0a1526}
.cover img{display:block;width:100%;height:auto}
.acts{display:grid;grid-template-columns:1fr;gap:9px}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:0 14px;
  border:1px solid rgba(245,196,106,.35);border-radius:12px;background:rgba(255,255,255,.03);
  color:var(--gold2);font:inherit;font-size:14px;font-weight:600;text-align:center;text-decoration:none;cursor:pointer;
  transition:background .15s ease,border-color .15s ease,color .15s ease}
.btn:hover{border-color:var(--gold);background:rgba(245,196,106,.12);color:#fff}
.btn.live{border-color:var(--gold);color:var(--gold)}
.btn.live:hover{background:var(--gold);color:#0b1730}
.btn.off{border-style:dashed;border-color:rgba(185,176,163,.28);color:rgba(185,176,163,.55);cursor:default;background:transparent}
.btn.primary{background:linear-gradient(180deg,#f7d089,#e0a33c);border-color:#e0a33c;color:#0b1730;font-weight:800}
.btn.primary:hover{background:linear-gradient(180deg,#ffe0a4,#eab04a);color:#0b1730}
.actions{display:flex;flex-wrap:wrap;gap:12px;margin-top:12px}
.backbar{display:flex;align-items:center;justify-content:space-between;gap:10px;margin:0 0 22px;
  padding-bottom:14px;border-bottom:1px solid var(--line)}
.back{background:none;border:0;padding:6px 0;color:var(--gold);font:inherit;font-size:14px;font-weight:700;cursor:pointer}
.backbar span{font-size:13px;font-weight:600;color:var(--muted)}
h2.page{font-size:clamp(23px,5vw,32px);font-weight:900;line-height:1.3;margin:0 0 10px;color:#fff}
.psub{margin:0 0 26px;font-size:15px;line-height:1.95;color:var(--muted);max-width:62ch}
.map{margin-top:30px;padding-top:26px;border-top:1px solid var(--line)}
.map:first-of-type{margin-top:8px;padding-top:0;border-top:0}
.mtitle{margin:0 0 14px;font-size:16px;font-weight:700;line-height:1.45;color:var(--gold2)}
.frame{position:relative;width:100%;max-width:640px;margin:0 auto;border:1px solid rgba(245,196,106,.3);
  border-radius:16px;overflow:hidden;background:#0a1526;box-shadow:0 10px 30px rgba(0,0,0,.4)}
.frame img{display:block;width:100%;height:100%;object-fit:cover}
.pin{position:absolute;transform:translate(-50%,-50%);display:flex;align-items:center;justify-content:center;
  width:26px;height:26px;border-radius:50%;background:#0b1730;border:2px solid var(--gold);color:var(--gold2);
  font-size:12px;font-weight:800;box-shadow:0 2px 8px rgba(0,0,0,.6)}
.fields{display:grid;grid-template-columns:1fr;gap:10px;margin-top:18px}
.field{display:grid;grid-template-columns:30px 1fr;align-items:center;gap:6px 10px}
.fnum{display:flex;align-items:center;justify-content:center;width:30px;height:30px;border-radius:50%;
  background:rgba(245,196,106,.14);border:1px solid rgba(245,196,106,.4);color:var(--gold);font-size:13px;font-weight:800}
.fin{width:100%;min-height:46px;padding:0 14px;border:1px solid rgba(245,196,106,.25);border-radius:12px;
  background:rgba(8,20,40,.85);color:var(--cream);font:inherit;font-size:16px;font-weight:500}
.fin::placeholder{color:rgba(185,176,163,.7)}
.fin:focus{outline:2px solid var(--gold);outline-offset:1px;border-color:var(--gold)}
.field.ok .fin{border-color:#43c08a;background:rgba(67,192,138,.10)}
.field.no .fin{border-color:#e2685a;background:rgba(226,104,90,.10)}
.mark{grid-column:2;font-size:13px;font-weight:700}
.field.ok .mark{color:#6fd8a4}
.field.no .mark{color:#f09084}
.bar{display:flex;flex-wrap:wrap;align-items:center;gap:12px;margin-top:20px}
.bar .btn{width:auto;padding:0 24px}
.score{padding:9px 16px;border-radius:999px;background:rgba(245,196,106,.14);border:1px solid rgba(245,196,106,.35);
  color:var(--gold2);font-size:14px;font-weight:700}
.score.full{background:rgba(67,192,138,.16);border-color:rgba(67,192,138,.5);color:#8ee3b6}
.verdict{margin:12px 0 0;font-size:14px;line-height:1.8;color:var(--muted)}
.qbar{display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px;margin:0 0 8px;padding:12px 16px;
  border-radius:14px;background:rgba(245,196,106,.08);border:1px solid var(--line);color:var(--gold2);font-size:14px;font-weight:700}
.qbar b{color:#fff}
.q{padding:20px 0;border-top:1px solid var(--line)}
.qt{display:flex;align-items:flex-start;gap:10px;margin:0 0 12px;font-size:16px;font-weight:700;line-height:1.75;color:#fff}
.qn{flex:0 0 28px;display:flex;align-items:center;justify-content:center;width:28px;height:28px;margin-top:2px;
  border-radius:50%;background:linear-gradient(180deg,#f7d089,#e0a33c);color:#0b1730;font-size:13px;font-weight:800}
.opts{display:grid;grid-template-columns:1fr;gap:9px}
.opt{width:100%;min-height:48px;padding:10px 16px;border:1px solid rgba(245,196,106,.22);border-radius:12px;
  background:rgba(255,255,255,.03);color:var(--cream);font:inherit;font-size:15px;font-weight:500;line-height:1.6;
  text-align:start;cursor:pointer;transition:background .15s ease,border-color .15s ease}
.opt:hover{border-color:var(--gold);background:rgba(245,196,106,.10)}
.opt.right{border-color:#43c08a;background:rgba(67,192,138,.14);color:#c8f4dc;font-weight:700}
.opt.wrong{border-color:#e2685a;background:rgba(226,104,90,.12);color:#ffd7d1}
.fb{margin:10px 0 0;font-size:14px;font-weight:700}
.fb.ok{color:#8ee3b6}
.fb.no{color:#f09084}
.why{margin:8px 0 0;font-size:14px;font-weight:500;line-height:1.9;color:var(--muted)}
.closing{margin:34px 0 0;padding-top:18px;border-top:1px solid var(--line);font-size:13px;font-weight:500;color:rgba(185,176,163,.75)}
p{font-size:16px;line-height:1.9;color:var(--muted)}
@media(min-width:768px){
 .card{padding:36px}
 .hero{padding:56px 36px 50px;margin-bottom:34px}
 .logo{width:122px;height:122px}
 .stages{grid-template-columns:repeat(2,1fr)}
 .sbody{grid-template-columns:150px 1fr;gap:16px}
 .pin{width:28px;height:28px;font-size:13px}
 .fields{grid-template-columns:1fr 1fr;gap:12px 20px}
 .opts{grid-template-columns:repeat(3,1fr)}
 .opt{min-height:56px}
 .btn{min-height:46px}
}
"""

s = re.sub(r'<style>.*?</style>', '<style>' + new_style + '</style>', s, flags=re.S)

# heavier font weights from Google
s = s.replace('family=Cairo:wght@400;600;800', 'family=Cairo:wght@500;600;900')

# keyword highlights in static copy
s = s.replace('<p class="tag">شرح ومراجعة دراسات اجتماعية للابتدائي والإعدادي</p>',
              '<p class="tag">شرح ومراجعة <span class="kw">دراسات اجتماعية</span> للابتدائي والإعدادي</p>')
s = s.replace('<h2 class="ghead">اختار صفك</h2>', '<h2 class="ghead">اختار <span class="kw">صفك</span></h2>')
s = s.replace('<h2 class="ghead">كلمني</h2>', '<h2 class="ghead">كلمني على <span class="kw">واتساب</span></h2>')
s = s.replace('<p>على واتساب، أي وقت.</p>', '<p>على واتساب، أي وقت. ابعت سؤالك وأنا برد عليك.</p>')
s = s.replace('المحتوى من الكتاب المدرسي.', 'المحتوى من <span class="kw">الكتاب المدرسي</span>.')
# map/game page copy generated in JS
s = s.replace("'<p class=\"psub\">اكتب اسم المكان اللي عند كل رقم في الخانة اللي جنبه، وبعدين دوس «صحّح» وتشوف الصح والغلط والنتيجة.</p>'",
              "'<p class=\"psub\">اكتب <span class=\"kw\">اسم المكان</span> اللي عند كل رقم في الخانة اللي جنبه، وبعدين دوس «صحّح» وتشوف الصح والغلط والنتيجة.</p>'")

open(p, 'w', encoding='utf-8').write(s)
print('style rewritten; Cairo weights:', 'wght@500;600;900' in s)
