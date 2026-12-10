import base64

LOGO = base64.b64encode(open('/downloads/gh-pages/images/logo.png','rb').read()).decode()

SHARED = """
*{box-sizing:border-box}
html,body{margin:0}
body{font-family:"Cairo","Segoe UI",Tahoma,sans-serif;color:#f3ead9;min-height:100vh;
  background:radial-gradient(900px 520px at 50% -160px, rgba(245,196,106,.20), rgba(245,196,106,0) 65%),
  linear-gradient(180deg,#08152e 0%,#050b1a 55%,#03060f 100%)}
a{color:inherit}
.wrap{max-width:1180px;margin:0 auto;padding:56px 22px 64px}
.top{display:flex;align-items:center;justify-content:space-between;gap:14px;margin-bottom:34px}
.backlink{font-size:14px;font-weight:700;color:#fde3b2;text-decoration:none;border:1px solid rgba(245,196,106,.35);
  border-radius:999px;padding:9px 18px;background:rgba(255,255,255,.03)}
h1{margin:0;font-size:clamp(26px,5vw,44px);font-weight:900;line-height:1.2;color:#fff}
.sub{margin:12px 0 0;font-size:clamp(14px,2.4vw,17px);line-height:1.9;color:#b9b0a3;font-weight:600;max-width:56ch}
"""

PORTAL = """<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>منصاتنا — الزمكان · Volt · Deutsch Academy</title>
<meta name="description" content="بوابة واحدة لكل المنصات: الزمكان للدراسات الاجتماعية، Volt للعلوم، Deutsch Academy للغة الألمانية.">
<meta property="og:type" content="website">
<meta property="og:title" content="منصاتنا — الزمكان · Volt · Deutsch Academy">
<meta property="og:description" content="بوابة واحدة لكل المنصات: الزمكان للدراسات الاجتماعية، Volt للعلوم، Deutsch Academy للغة الألمانية.">
<meta property="og:image" content="https://thespacetimeeg.github.io/spacetime/share-card.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@600;700;900&display=swap" rel="stylesheet">
<style>__SHARED__
.doors{display:grid;grid-template-columns:1fr;gap:18px;margin-top:34px}
.door{position:relative;overflow:hidden;border-radius:24px;padding:26px 24px 24px;text-decoration:none;
  border:1px solid rgba(255,255,255,.10);display:flex;flex-direction:column;gap:14px;min-height:270px;
  transition:transform .16s ease, box-shadow .16s ease}
.door:hover{transform:translateY(-3px);box-shadow:0 22px 60px rgba(0,0,0,.45)}
.door .mark{width:74px;height:74px;border-radius:20px;display:flex;align-items:center;justify-content:center;flex:0 0 auto}
.door .nm{font-size:26px;font-weight:900;line-height:1.2}
.door .ds{font-size:14.5px;line-height:1.8;font-weight:600;opacity:.92}
.door .go{margin-top:auto;display:inline-flex;align-items:center;justify-content:center;min-height:46px;
  border-radius:12px;font-size:14.5px;font-weight:800;padding:0 22px}
.d-z{background:linear-gradient(160deg,#0b1c3a,#050b1a 70%);border-color:rgba(245,196,106,.35)}
.d-z .nm{color:#f5c46a}.d-z .ds{color:#c9bfae}
.d-z .go{background:#7a1f3d;color:#fde3b2;border:1px solid rgba(253,227,178,.25)}
.d-z .mark{background:#f6efe2}
.d-z .mark img{width:60px;height:60px;border-radius:14px}
.d-v{background:linear-gradient(160deg,#141414,#0a0a0a 70%);border-color:rgba(255,210,30,.45)}
.d-v .nm{color:#ffd21e}.d-v .ds{color:#c9c9c9}
.d-v .go{background:#ffd21e;color:#111;border:1px solid #ffd21e}
.d-v .mark{background:#ffd21e;color:#111;font-size:38px;font-weight:900}
.d-d{background:linear-gradient(160deg,#ffffff,#f2f2f2 70%);border-color:rgba(0,0,0,.10)}
.d-d .nm{color:#111}.d-d .ds{color:#4a4a4a}
.d-d .go{background:#111;color:#fff;border:1px solid #111}
.d-d .mark{background:#111;color:#fff;font-size:22px;font-weight:900;letter-spacing:1px}
.d-d .flag{display:flex;gap:4px;margin-top:2px}
.d-d .flag i{width:26px;height:5px;border-radius:2px;display:block}
@media(min-width:820px){ .doors{grid-template-columns:repeat(3,1fr)} }
@media(min-width:820px){ .wrap{min-height:100vh;display:flex;flex-direction:column;justify-content:center} }
</style></head><body>
<div class="wrap">
  <h1>منصاتنا</h1>
  <p class="sub">اختار الباب اللي عايز تدخله.</p>
  <div class="doors">
    <a class="door d-z" href="spacetime.html">
      <div class="mark"><img src="data:image/png;base64,__LOGO__" alt="الزمكان"></div>
      <div class="nm">الزمكان</div>
      <div class="ds">دراسات اجتماعية للابتدائي والإعدادي — خرائط وألعاب وأسئلة من منهج الوزارة.</div>
      <div class="go">ادخل الزمكان</div>
    </a>
    <a class="door d-v" href="volt.html">
      <div class="mark">⚡</div>
      <div class="nm">Volt</div>
      <div class="ds">العلوم — معادلات وتجارب وأفكار، بشرح مبسط وأسئلة على كل درس.</div>
      <div class="go">ادخل Volt</div>
    </a>
    <a class="door d-d" href="deutsch.html" lang="de" dir="ltr">
      <div class="mark">DA</div>
      <div class="nm">Deutsch Academy</div>
      <div class="ds">Deutsch für Schülerinnen und Schüler — Kurse, Materialien und Übungen.</div>
      <div class="go">Betreten</div>
      <div class="flag"><i style="background:#111"></i><i style="background:#d21f2b"></i><i style="background:#f2c200"></i></div>
    </a>
  </div>
</div>
<script>
(function(){var s=location.search;if(/[?&](g|v)=/.test(s)){location.replace('spacetime.html'+s);}})();
</script>
</body></html>
"""

VOLT = """<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Volt — العلوم</title>
<meta name="description" content="Volt — منصة العلوم: معادلات وتجارب وأفكار.">
<meta property="og:type" content="website">
<meta property="og:title" content="Volt — العلوم">
<meta property="og:description" content="معادلات وتجارب وأفكار في العلوم.">
<meta property="og:image" content="https://thespacetimeeg.github.io/spacetime/share-card.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@600;700;900&display=swap" rel="stylesheet">
<style>__SHARED__
body{background:radial-gradient(800px 460px at 20% -120px, rgba(255,210,30,.22), rgba(255,210,30,0) 65%),linear-gradient(180deg,#141414 0%,#0a0a0a 60%,#050505 100%)}
h1,.nm{color:#ffd21e}
.sub{color:#c9c9c9}
.backlink{color:#ffd21e;border-color:rgba(255,210,30,.4)}
.bolt{font-size:64px;line-height:1;margin-bottom:6px}
.hero{display:flex;align-items:center;gap:18px;flex-wrap:wrap}
.secs{display:grid;grid-template-columns:1fr;gap:16px;margin-top:34px}
.sec{border:1px solid rgba(255,210,30,.30);border-radius:20px;padding:22px;background:rgba(255,255,255,.03)}
.sec h2{margin:0 0 8px;font-size:22px;font-weight:900;color:#fff}
.sec p{margin:0 0 16px;font-size:14.5px;line-height:1.9;color:#c9c9c9;font-weight:600}
.sec .btn{display:inline-flex;align-items:center;min-height:44px;padding:0 22px;border-radius:12px;
  background:#ffd21e;color:#111;font-weight:800;font-size:14px;text-decoration:none}
@media(min-width:820px){.secs{grid-template-columns:repeat(3,1fr)}}
</style></head><body>
<div class="wrap">
  <div class="top"><a class="backlink" href="index.html">→ كل المنصات</a></div>
  <div class="hero"><div class="bolt">⚡</div><div><h1>Volt</h1>
    <p class="sub">العلوم بشرح مبسط: المعادلات والتجارب والأفكار، وأسئلة على كل درس.</p></div></div>
  <div class="secs">
    <div class="sec" id="equations"><h2>المعادلات</h2>
      <p>قوانين الدرس والمعادلات الأساسية مجمعة في مكان واحد، مع طريقة التعويض وحل المسائل خطوة بخطوة.</p>
      <a class="btn" href="https://wa.me/201287479146" target="_blank" rel="noreferrer">اسأل على واتساب</a></div>
    <div class="sec" id="experiments"><h2>التجارب</h2>
      <p>تجارب المنهج بخطواتها والنتيجة المتوقعة، وتفسير اللي بيحصل في كل خطوة.</p>
      <a class="btn" href="https://wa.me/201287479146" target="_blank" rel="noreferrer">اسأل على واتساب</a></div>
    <div class="sec" id="ideas"><h2>أفكار</h2>
      <p>أفكار تربط الدرس بالحياة، وأسئلة تفكير تفتح دماغك على الدرس الجديد.</p>
      <a class="btn" href="https://wa.me/201287479146" target="_blank" rel="noreferrer">اسأل على واتساب</a></div>
  </div>
</div></body></html>
"""

DEUTSCH = """<!doctype html><html lang="de" dir="ltr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Deutsch Academy</title>
<meta name="description" content="Deutsch Academy — Deutsch für Schülerinnen und Schüler.">
<meta property="og:type" content="website">
<meta property="og:title" content="Deutsch Academy">
<meta property="og:description" content="Deutsch für Schülerinnen und Schüler — Kurse, Materialien und Übungen.">
<meta property="og:image" content="https://thespacetimeeg.github.io/spacetime/share-card.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@600;700;900&display=swap" rel="stylesheet">
<style>__SHARED__
body{color:#111;background:radial-gradient(800px 460px at 80% -120px, rgba(210,31,43,.12), rgba(210,31,43,0) 65%),linear-gradient(180deg,#ffffff 0%,#f4f4f4 60%,#ececec 100%)}
h1{color:#111}
.sub{color:#4a4a4a}
.backlink{color:#111;border-color:rgba(0,0,0,.18);background:#fff}
.flag{display:flex;gap:5px;margin:14px 0 0}
.flag i{width:34px;height:6px;border-radius:3px;display:block}
.secs{display:grid;grid-template-columns:1fr;gap:16px;margin-top:34px}
.sec{border:1px solid rgba(0,0,0,.10);border-radius:20px;padding:22px;background:#fff}
.sec h2{margin:0 0 8px;font-size:21px;font-weight:900;color:#111}
.sec p{margin:0 0 16px;font-size:14.5px;line-height:1.85;color:#4a4a4a;font-weight:600}
.sec .btn{display:inline-flex;align-items:center;min-height:44px;padding:0 22px;border-radius:12px;
  background:#111;color:#fff;font-weight:800;font-size:14px;text-decoration:none}
@media(min-width:820px){.secs{grid-template-columns:repeat(3,1fr)}}
</style></head><body>
<div class="wrap">
  <div class="top"><a class="backlink" href="index.html">← Alle Plattformen</a></div>
  <h1>Deutsch Academy</h1>
  <p class="sub">Deutsch für Schülerinnen und Schüler — Kurse, Materialien und Übungen.</p>
  <div class="flag"><i style="background:#111"></i><i style="background:#d21f2b"></i><i style="background:#f2c200"></i></div>
  <div class="secs">
    <div class="sec"><h2>Kurse</h2><p>Deutschkurse für die Schule — Schritt für Schritt, mit Übungen zu jeder Lektion.</p>
      <a class="btn" href="https://www.facebook.com/DeutschAcademyEG" target="_blank" rel="noreferrer">Zur Facebook-Seite</a></div>
    <div class="sec"><h2>Materialien</h2><p>Arbeitsblätter und Zusammenfassungen zum Wiederholen und Üben.</p>
      <a class="btn" href="https://www.facebook.com/DeutschAcademyEG" target="_blank" rel="noreferrer">Zur Facebook-Seite</a></div>
    <div class="sec"><h2>Kontakt</h2><p>Fragen? Schreib uns auf Facebook — wir antworten so schnell wie möglich.</p>
      <a class="btn" href="https://www.facebook.com/DeutschAcademyEG" target="_blank" rel="noreferrer">Kontakt</a></div>
  </div>
</div></body></html>
"""

for name, html in (('portal', PORTAL), ('volt', VOLT), ('deutsch', DEUTSCH)):
    out = html.replace('__SHARED__', SHARED).replace('__LOGO__', LOGO)
    open('/downloads/gh-pages/page-%s.html' % name, 'w', encoding='utf-8').write(out)
    print(name, len(out))
