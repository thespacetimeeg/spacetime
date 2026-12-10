import re, io, base64, os
from PIL import Image

root = '/downloads/gh-pages'
src = open(root + '/src.html', encoding='utf-8').read()

# --- font link + typography block ---
font_link = """<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;800&display=swap" rel="stylesheet">
"""
if 'fonts.googleapis.com' not in src:
    src = src.replace('<title>', font_link + '<title>', 1)

# base font stack
src = src.replace(
    'font-family:"Segoe UI",Tahoma,"Noto Naskh Arabic",system-ui,sans-serif',
    'font-family:"Cairo","Segoe UI",Tahoma,system-ui,sans-serif',
)

# type scale overrides appended to the stylesheet
type_css = """
/* ---- typography system ---- */
:root{--ink:#251f21;--ink2:#5c5450;--navy:#1f2f5c;--orange:#f28c28;--line:#ded9d6;--cream:#f6efe2}
body{font-family:"Cairo","Segoe UI",Tahoma,system-ui,sans-serif;font-weight:400;font-size:16px;line-height:1.85;letter-spacing:0;color:var(--ink);-webkit-font-smoothing:antialiased}
p{margin:0 0 14px;font-size:16px;line-height:1.9;color:var(--ink2)}
h1.title{font-size:clamp(26px,6vw,40px);font-weight:800;line-height:1.3;letter-spacing:-.2px;margin:0 0 10px}
.tag{font-size:15px;line-height:1.9;font-weight:400;color:#f3ead9;max-width:360px;margin:0 auto}
h2.ghead{font-size:clamp(19px,4.4vw,24px);font-weight:800;line-height:1.35;margin:0 0 14px;color:var(--ink)}
h2.page{font-size:clamp(22px,5vw,30px);font-weight:800;line-height:1.3;margin:0 0 10px;color:var(--navy)}
.glabel{font-size:12px;font-weight:600;letter-spacing:.4px;color:#9a918c;margin:30px 0 6px}
h3.sname{font-size:17px;font-weight:700;line-height:1.4;margin:0 0 12px;color:var(--ink)}
h3.mtitle{font-size:16px;font-weight:700;line-height:1.45;margin:0 0 14px;color:var(--ink)}
.psub{font-size:15px;line-height:1.9;color:var(--ink2);margin:0 0 24px;max-width:60ch}
.btn{font-family:inherit;font-size:14px;font-weight:600;line-height:1.4;min-height:44px;border-radius:12px;padding:0 14px;transition:background .15s ease,border-color .15s ease,color .15s ease}
.btn.primary{font-weight:700}
.nav a{font-size:14px;font-weight:600;min-height:40px;padding:0 18px;border-radius:999px}
.back{font-size:14px;font-weight:600}
.backbar span{font-size:13px;font-weight:600;color:#8a817c}
.qt{font-size:16px;font-weight:600;line-height:1.75;color:var(--ink)}
.opt{font-size:15px;font-weight:400;line-height:1.6;min-height:48px;border-radius:12px}
.opt.right{font-weight:700}
.fin{font-size:16px;font-weight:400;min-height:46px;border-radius:12px}
.fnum,.pin,.qn{font-weight:700;font-variant-numeric:tabular-nums}
.score{font-size:14px;font-weight:700;padding:9px 16px;border-radius:999px}
.fb{font-size:14px;font-weight:700}
.why{font-size:14px;font-weight:400;line-height:1.9;color:var(--ink2)}
.qbar{font-size:14px;font-weight:600;border-radius:14px;padding:12px 16px}
.closing{font-size:13px;font-weight:400;line-height:1.8;color:#8a817c;margin:34px 0 0;padding-top:18px}
.stage{border-radius:18px;padding:16px}
.cover{border-radius:12px}
.verdict{font-size:14px;line-height:1.8;color:var(--ink2)}
@media(min-width:768px){
  p{font-size:16.5px}
  .psub{font-size:15.5px}
  .btn{font-size:14px;min-height:46px}
  .opt{font-size:15px;min-height:54px}
  .stage{padding:18px}
}
"""
if False:
    src = src.replace('</style>', type_css + '</style>', 1)

open(root + '/src.html', 'w', encoding='utf-8').write(src)
print('src patched', 'Cairo' in src)

# --- rebuild the single-file index.html with inlined images ---
def emb(fn, w, q):
    im = Image.open(root + '/images/' + fn).convert('RGB')
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    b = io.BytesIO()
    im.save(b, 'JPEG', quality=q, optimize=True, progressive=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()

html = src
for fn in ['models-p4.jpg', 'models-p5.jpg', 'models-p6.jpg', 'models-prep1.jpg', 'models-prep2.jpg', 'models-prep3.jpg']:
    html = html.replace("'" + fn + "'", "'" + emb(fn, 320, 78) + "'")
html = html.replace('src="coloring.jpg"', 'src="' + emb('coloring.jpg', 320, 80) + '"')
html = html.replace('src="research.jpg"', 'src="' + emb('research.jpg', 320, 80) + '"')
for fn in ['map-p4-a.jpg', 'map-p4-b.jpg']:
    html = html.replace("'" + fn + "'", "'" + emb(fn, 1100, 80) + "'")
lg = Image.open(root + '/images/logo.png').convert('RGBA')
b = io.BytesIO()
lg.save(b, 'PNG', optimize=True)
html = html.replace('src="logo.png"', 'src="data:image/png;base64,' + base64.b64encode(b.getvalue()).decode() + '"')
open(root + '/index.html', 'w', encoding='utf-8').write(html)
print('index.html', os.path.getsize(root + '/index.html') // 1024, 'KB')
