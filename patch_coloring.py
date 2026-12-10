import re, sys
p='/downloads/gh-pages/src.html'
s=open(p,encoding='utf-8').read()
orig=s

# 1) CSS
css = """.ccard{grid-column:1/-1;border-color:rgba(245,196,106,.40);
  background:linear-gradient(180deg,rgba(122,31,61,.22),rgba(255,255,255,.02))}
.cbody{display:grid;grid-template-columns:118px 1fr;gap:16px;align-items:center}
.ctext{display:flex;flex-direction:column;gap:12px;align-items:flex-start}
.cnote{margin:0;font-size:14.5px;line-height:1.9;color:var(--muted)}
.ctext .btn{width:auto;min-width:180px;padding:0 24px}
@media(min-width:768px){.cbody{grid-template-columns:170px 1fr}}
"""
if '.ccard{' not in s:
    s = s.replace('.racts .btn{width:auto;min-width:170px;padding:0 24px}', '.racts .btn{width:auto;min-width:170px;padding:0 24px}\n'+css, 1)

# 2) constant
if 'COLORING_URL' not in s:
    s = s.replace("const RESEARCH_URL = 'https://wa.me/201287479146';",
                  "const RESEARCH_URL = 'https://wa.me/201287479146';\nconst COLORING_URL = 'https://wa.me/201287479146';", 1)

# 3) card markup, right after the research card article
anchor = """+ '<div class="racts"><a class="btn live" href="'+RESEARCH_URL+'" target="_blank" rel="noreferrer">الأبحاث</a></div></div></article>';"""
card = """+ '<div class="racts"><a class="btn live" href="'+RESEARCH_URL+'" target="_blank" rel="noreferrer">الأبحاث</a></div></div></article>'
  + '<article class="stage ccard"><h3 class="sname">كراسة <span class="kw">التلوين</span> — ١٠٠ صفحة</h3>'
  + '<div class="cbody"><div class="cover"><img src="coloring.jpg" alt="غلاف كراسة التلوين"></div>'
  + '<div class="ctext"><p class="cnote">١٠٠ صفحة تلوين وأنشطة تغذّي الذاكرة، ومعاها باك ستيكرات من المناهج التلاتة. الكراسة جاهزة للطلب على واتساب — ابعتلي وأنا برد عليك بالتفاصيل.</p>'
  + '<a class="btn live" href="'+COLORING_URL+'" target="_blank" rel="noreferrer">اطلب الكراسة</a></div></div></article>';"""
if 'ccard' not in s:
    assert anchor in s, 'anchor not found'
    s = s.replace(anchor, card, 1)

open(p,'w',encoding='utf-8').write(s)
print('patched', len(orig), '->', len(s), '| ccard', s.count('ccard'), '| COLORING_URL', s.count('COLORING_URL'))
