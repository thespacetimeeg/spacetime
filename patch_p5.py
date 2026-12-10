# -*- coding: utf-8 -*-
"""Add p5 (50 MCQ) to the static site and fix per-stage quiz/maps wiring.
Idempotent: safe to re-run."""
import json, re, sys

SRC = '/downloads/gh-pages/src.html'
s = open(SRC, encoding='utf-8').read()
orig = s

# ---------- 1) per-stage live buttons ----------
old_block = """  const maps = s.ready
    ? '<button type="button" class="btn live" data-go="maps">الخرائط</button><button type="button" class="btn live" data-go="games">الألعاب</button>'
    : '<span class="btn off">الخرائط</span><span class="btn off">الألعاب</span>';"""
new_block = """  const hasMaps = !!(MAPS[s.id]&&MAPS[s.id].length), hasQuiz = !!(QUIZ[s.id]&&QUIZ[s.id].length);
  const maps = (hasMaps
      ? '<button type="button" class="btn live" data-go="maps" data-stage="'+s.id+'">الخرائط</button>'
      : '<span class="btn off">الخرائط</span>')
    + (hasQuiz
      ? '<button type="button" class="btn live" data-go="games" data-stage="'+s.id+'">الألعاب</button>'
      : '<span class="btn off">الألعاب</span>');"""
if new_block not in s:
    assert old_block in s, 'stage card block not found'
    s = s.replace(old_block, new_block, 1)

# ---------- 2) click handler uses the button's own stage ----------
old_click = "  if(go){ const s=STAGES.find(x=>x.ready); go.dataset.go==='maps'?renderMaps(s):renderGames(s); }"
new_click = "  if(go){ const s=STAGES.find(x=>x.id===go.dataset.stage)||STAGES.find(x=>x.ready); go.dataset.go==='maps'?renderMaps(s):renderGames(s); }"
if new_click not in s:
    assert old_click in s, 'click handler not found'
    s = s.replace(old_click, new_click, 1)

# ---------- 3) current maps / current quiz instead of hardcoded p4 ----------
if 'let currentMaps=[];' not in s:
    s = s.replace("const answered={};", "let answered={};\nlet currentMaps=[];\nlet currentQuiz=[];", 1)
    assert 'let currentQuiz=[];' in s, 'state vars not added'
s = s.replace('(MAPS.p4||[])', '(currentMaps||[])')
s = s.replace("function renderMaps(stage){\n  const list=MAPS[stage.id]||[];",
              "function renderMaps(stage){\n  const list=MAPS[stage.id]||[]; currentMaps=list;", 1)
s = s.replace("function renderGames(stage){\n  const qs=QUIZ[stage.id]||[];",
              "function renderGames(stage){\n  const qs=QUIZ[stage.id]||[]; currentQuiz=qs; answered={};", 1)
s = s.replace("  const qs=QUIZ.p4; const q=qs[qi]; if(answered[qi]) return;",
              "  const qs=currentQuiz; const q=qs[qi]; if(answered[qi]) return;", 1)

# ---------- 4) inject the p5 questions ----------
data = json.load(open('/downloads/quiz/p5.json', encoding='utf-8'))
qs = data['p5']
lit = json.dumps(qs, ensure_ascii=False, indent=0)
inject = "\nObject.assign(QUIZ, {p5: " + lit + "});\n"
if 'Object.assign(QUIZ, {p5:' not in s:
    i = s.index('const QUIZ = {')
    j = s.index('\n};', i) + len('\n};')
    s = s[:j] + inject + s[j:]

open(SRC, 'w', encoding='utf-8').write(s)
print('patched', len(orig), '->', len(s))
print('checks:',
      'data-stage' in s,
      'currentQuiz=qs' in s,
      'Object.assign(QUIZ, {p5:' in s,
      'QUIZ.p4' in s)
