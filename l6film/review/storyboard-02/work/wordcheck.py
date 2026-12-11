"""My own check of every quoted-word time on the board against the frozen clock (not the board's regex)."""
import json, re, sys, os
P6 = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
cues = json.load(open(os.path.join(P6, 'tools', 'board-cues.json')))['cues']
words = []
for k, v in cues.items():
    if v['type'] == 'line':
        for w in v['words']:
            words.append((w[1], w[2], w[0], k))
norm = lambda s: re.sub(r'[^a-z0-9#]', '', s.lower().replace('♯', '#'))
sb = open(os.path.join(P6, 'STORYBOARD.md')).read()
shots = sb.split('\n## Shots\n', 1)[1].split('\n## The hosts', 1)[0]
n = bad = 0
seen = []
for line in shots.split('\n'):
    m = re.match(r'\| (\d+[a-z]?)\s+\|', line)
    if not m:
        continue
    rid = m.group(1)
    # any "token" followed within 40 chars by (time) or bare time
    for mm in re.finditer(r'"([^"]{1,40}?)"(?: before "([^"]+?)")?[^"()]{0,12}\(?(\d{1,3}\.\d{2})\)?', line):
        tok, before, t = mm.group(1), mm.group(2), float(mm.group(3))
        first = norm(tok.split()[0]) if tok.split() else ''
        if not first:
            continue
        near = [w for w in words if abs(w[0] - t) <= 0.011]
        ok = any(norm(w[2]).startswith(first) or first.startswith(norm(w[2])) for w in near)
        n += 1
        if not ok:
            # maybe it is a label landing time not keyed to the token (e.g. a label text then a time)
            best = min(words, key=lambda w: abs(w[0] - t))
            seen.append((rid, tok, t, best))
print(n, 'quoted token + time pairs;', len(seen), 'do not match a word start of that token:')
for rid, tok, t, best in seen:
    print(f'  {rid:4s} "{tok}" {t:7.2f}  nearest word "{best[2]}" {best[0]:.2f} ({best[3]})')
