# -*- coding: utf-8 -*-
"""Append the 40 extra p4 questions so الصف الرابع has 50 in total.
Idempotent."""
import json

SRC = '/downloads/gh-pages/src.html'
s = open(SRC, encoding='utf-8').read()
extra = json.load(open('/downloads/quiz/p4extra.json', encoding='utf-8'))
lit = json.dumps(extra, ensure_ascii=False, indent=0)

marker = 'QUIZ.p4 = QUIZ.p4.concat('
if marker in s:
    print('already patched')
else:
    anchor = '\nObject.assign(QUIZ, {p5:'
    i = s.index(anchor)
    block = '\nQUIZ.p4 = QUIZ.p4.concat(' + lit + ');\n'
    s = s[:i] + block + s[i:]
    open(SRC, 'w', encoding='utf-8').write(s)
    print('patched, size', len(s))
