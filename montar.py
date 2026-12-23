"""Monta o index.html: junta o modelo com a lista de especialistas (família -> { login: posição })."""
import json, sys
d = json.load(open(sys.argv[1], encoding='utf-8'))
fam = {}
for p in d['pessoas']:
    for f, n in p['esp']: fam.setdefault(f, {})[p['login']] = n
js = json.dumps(fam, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c')
m = open('modelo.html', encoding='utf-8').read()
assert m.count('/*ESPECIALISTAS*/{}') == 1
open('index.html', 'w', encoding='utf-8').write(m.replace('/*ESPECIALISTAS*/{}', js))
print(len(fam), 'famílias')
