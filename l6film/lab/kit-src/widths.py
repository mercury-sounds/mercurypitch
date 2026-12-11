#!/usr/bin/env python3
"""Every label the board measures, measured as rendered, and the board's clearances run again on that ink.

  python3 -I lab/kit-src/widths.py record   run tools/board-geom.py once, recording every string its type model
                                            measures (text, family, size, weight): lab/kit-type/strings.json
  $S/bin/heavy node lab/kit-src/widths.mjs  render each string in Chromium as the kit sets it (L.text: the film's
                                            fonts, Outfit in tabular figures, a sharp as L.spellInto sets it, mono
                                            with its .18 em tracking) at 4x, one still each: lab/kit-type/shots/
  python3 -I lab/kit-src/widths.py check    read each still's ink (any coverage of 16/255 or more, the 4x pixels,
                                            so to 0.25 px) and its advance (lab/kit-type/rendered.json), then run
                                            tools/board-geom.py --tight again with tools/board_lib.measure answering
                                            from the rendered ink: writes lab/kit-type/WIDTHS.md (every string, board
                                            against rendered; every clearance from 12 to 13 px as rendered, and any
                                            under 12 px with the still, the shot's row, it breaks)

The capital, x, ascender and descender probes ('H', 'x', 'dlkb', 'gjpqy') stay PIL's: the kit places every
baseline with those numbers (L.METRICS, L.capBase), so a baseline is where the board puts it and only the ink
round it is the browser's. Strokes stay the board's geometry: the probe (lab/kit-probe/RESULTS.md) has every
stroke on its HANDOFFS pixels within 0.5 px; a capsule's, a stair's or a panel's outline is stroked outside its
box (DECISIONS 131), so a clearance inside it is the board's, and one outside it is 1.5 or 2 px less (listed).
"""
import contextlib
import io
import json
import os
import re
import runpy
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
OUT = os.path.join(ROOT, 'lab', 'kit-type')
sys.path.insert(0, os.path.join(ROOT, 'tools'))
sys.dont_write_bytecode = True
import board_lib  # noqa: E402

PROBES = {'H', 'x', 'dlkb', 'gjpqy'}
PIL_MEASURE = board_lib.measure


def curly(text):
    """the text as the kit sets it: the board writes straight quotes, the film typographic ones (“ ” and ’)"""
    out, opening = [], True
    for ch in text:
        if ch == '"':
            out.append('“' if opening else '”'); opening = not opening
        else:
            out.append('’' if ch == "'" else ch)
    return ''.join(out)


def key(text, fam, size, wt):
    return f'{fam}|{wt or board_lib.WEIGHT[fam]}|{round(size * 100) / 100:g}|{text}'      # as JavaScript prints the number


def run_geom(args):
    sys.argv = ['board-geom.py'] + args
    g = runpy.run_path(os.path.join(ROOT, 'tools', 'board-geom.py'), run_name='board_geom')
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        code = g['main']()
    return code, buf.getvalue(), g


def record():
    seen = {}

    def rec(text, fam='outfit', size=30, wt=None):
        r = PIL_MEASURE(text, fam, size, wt)
        if text not in PROBES:
            k = key(text, fam, size, wt)
            seen.setdefault(k, {'text': text, 'fam': fam, 'size': round(size * 100) / 100, 'wt': wt or board_lib.WEIGHT[fam], 'board': r})
        return r
    board_lib.measure = rec
    run_geom(['--tight'])
    # every string with a quote mark also as the film sets it (typographic quotes), measured by PIL for the table
    for d in list(seen.values()):
        c = curly(d['text'])
        if c != d['text']:
            seen.setdefault(key(c, d['fam'], d['size'], d['wt']), {**d, 'text': c, 'board': PIL_MEASURE(c, d['fam'], d['size'], d['wt']), 'straight': d['text']})
    os.makedirs(OUT, exist_ok=True)
    items = sorted(seen.values(), key=lambda d: (d['fam'], d['size'], d['text']))
    json.dump(items, open(os.path.join(OUT, 'strings.json'), 'w'), ensure_ascii=False, indent=0)
    print(f'{len(items)} strings: lab/kit-type/strings.json')


def ink_of(path, scale=4, thresh=16):
    from PIL import Image
    im = Image.open(path).convert('L')
    w, h = im.size
    px = im.load()
    xs, ys = [], []
    cols = [any(px[x, y] >= thresh for y in range(h)) for x in range(w)]
    rows = [any(px[x, y] >= thresh for x in range(w)) for y in range(h)]
    if not any(cols):
        return None
    x0 = cols.index(True); x1 = w - cols[::-1].index(True)
    y0 = rows.index(True); y1 = h - rows[::-1].index(True)
    return x0 / scale, x1 / scale, y0 / scale, y1 / scale


def check():
    items = json.load(open(os.path.join(OUT, 'strings.json')))
    shots = json.load(open(os.path.join(OUT, 'shots.json')))
    rendered = {}
    for it in items:
        k = key(it['text'], it['fam'], it['size'], it['wt'])
        s = shots.get(k)
        if not s:
            continue
        ink = ink_of(os.path.join(OUT, 'shots', s['file']))
        if ink is None:
            continue
        # the still's crop starts at (ox, oy) screen px with the text's left baseline point at (bx, by)
        l = ink[0] + s['ox'] - s['bx']; r = ink[1] + s['ox'] - s['bx']
        top = s['by'] - (ink[2] + s['oy']); bot = (ink[3] + s['oy']) - s['by']
        rendered[k] = {'adv': s['adv'], 'l': l, 'r': r, 'top': top, 'bot': bot}
    json.dump(rendered, open(os.path.join(OUT, 'rendered.json'), 'w'), indent=0)

    def meas(text, fam='outfit', size=30, wt=None):
        if text in PROBES:
            return PIL_MEASURE(text, fam, size, wt)
        r = rendered.get(key(curly(text), fam, size, wt)) or rendered.get(key(text, fam, size, wt))     # as the film sets it
        if not r:
            return PIL_MEASURE(text, fam, size, wt)
        return r['adv'], min(0.0, r['l']), max(r['r'], r['adv']), r['top'], r['bot']
    # the board's run on its own type model, then on the rendered one
    board_lib.measure = PIL_MEASURE
    _, out_b, _ = run_geom(['--tight'])
    board_lib.measure = meas
    code, out_r, _ = run_geom(['--tight'])

    def parse(out):
        cur, tight, fails = None, {}, []
        for ln in out.splitlines():
            m = re.match(r'^(ok|FAIL)\s+(.*?)\s+\(\d+ type', ln)
            if m:
                cur = m.group(2); continue
            m = re.match(r'^\s+tight ([\d.]+) px: (.*)$', ln)
            if m and cur:
                tight.setdefault(m.group(2), []).append((float(m.group(1)), cur)); continue
            if ln.startswith('       ') and cur and 'tight' not in ln:
                fails.append((cur, ln.strip()))
            elif ln.startswith('FAIL '):
                fails.append(('-', ln[5:].strip()))
        return tight, fails
    tb, fb = parse(out_b)
    tr, fr = parse(out_r)
    # every pair the board has from 12.0 to 13 px, as rendered
    rows = []
    for what, occ in tb.items():
        dmin_b = min(d for d, _ in occ)
        if dmin_b > 13.0001:
            continue
        stills_b = sorted({s for _, s in occ})
        occ_r = tr.get(what, [])
        broke = [(c, l) for c, l in fr if what.split(' to ')[0] in l or what.split(' inside ')[0] in l]
        if occ_r:
            dmin_r = min(d for d, _ in occ_r)
        else:
            # gone from the 12 to 16 band: either clearer, or under 12 (a failure line names it)
            m = [re.search(r': ([\d.]+) px', l) for c, l in fr if what.replace(' inside its own ', ': ').split(':')[0] in l]
            dmin_r = None
        rows.append({'what': what, 'board': dmin_b, 'rendered': dmin_r, 'stills': stills_b})
    under = [(c, l) for c, l in fr if (c, l) not in fb]
    json.dump({'rows': rows, 'new_fails': under}, open(os.path.join(OUT, 'clearances.json'), 'w'), indent=1, ensure_ascii=False)

    md = ['# Every label as rendered, and the tight clearances on that ink', '',
          'Written by `lab/kit-src/widths.py` (see its header for the three steps, all run in `P`). Each string the board measures '
          '(`tools/board_lib.py`, PIL on the film\'s font files) was rendered in Chromium as the kit sets it (`L.text`: the film\'s '
          'fonts as `fonts.css.txt` loads them, Outfit in tabular figures, a sharp as `L.spellInto` sets it, JetBrains Mono with its '
          '.18 em tracking; a string the board writes with straight quotes also with the typographic ones the film sets, “ ” and ’, '
          'and the clearances run on those) at 4x, one still each in `lab/kit-type/shots/`, and its ink read from the pixels (any coverage of '
          '16/255 or more, to 0.25 px) and its advance from the SVG. Then `tools/board-geom.py --tight` ran again with every '
          'string\'s box from that ink. Baselines stay the board\'s (the kit sets them with the same PIL numbers, `L.METRICS`).', '']
    # the clearances
    low = [r for r in rows if r['rendered'] is not None and r['rendered'] < 12 - 0.01]
    md += ['## Clearances under 12 px as rendered', '']
    if under:
        md += ['| Still (shot row) | As rendered |', '| - | - |'] + [f'| {c} | {l} |' for c, l in under] + ['']
    else:
        md += ['None: every clearance the board has at 12.0 px or more is 12 px or more on the rendered ink.', '']
    md += ['## The tight clearances (the board\'s 12.0 to 13 px), as rendered', '',
           f'{len(rows)} pairs (each listed once, with every still the board checks it in). "Board" is the board\'s least clearance, '
           '"rendered" the least on the rendered ink; a blank rendered value means the pair is no longer under 16 px.', '',
           '| Pair | Board (px) | Rendered (px) | Stills |', '| - | - | - | - |']
    for r in sorted(rows, key=lambda r: (r['rendered'] if r['rendered'] is not None else 99)):
        st = r['stills']
        md.append(f"| {r['what'].replace('|', '/')} | {r['board']:.1f} | {'' if r['rendered'] is None else f'{r['rendered']:.1f}'} | {st[0]}{f' (+{len(st) - 1} more)' if len(st) > 1 else ''} |")
    md += ['', '## Every string: the board\'s measure against the rendered one', '',
           'Advance and ink in px at the string\'s size; ink x from its start point, ink y as rise above and fall below the baseline. '
           'Δ is rendered minus board.', '',
           '| Font | Size | String | Advance (board, rendered, Δ) | Right end, max(ink, advance) (board, rendered, Δ) | Ink top (board, rendered) | Ink bottom (board, rendered) |',
           '| - | - | - | - | - | - | - |']
    worst = []
    for it in items:
        k = key(it['text'], it['fam'], it['size'], it['wt'])
        r = rendered.get(k)
        b = it['board']
        if not r:
            md.append(f"| {it['fam']} {it['wt']} | {it['size']:g} | {it['text'].replace('|', '/')} | {b[0]:.1f}, -, - | | | |")
            continue
        end = max(r['r'], r['adv'])                     # the board's right: max(ink right, advance)
        da, dr = r['adv'] - b[0], end - b[2]
        worst.append((abs(dr), abs(da), it['text'], it['size'], da, dr))
        md.append(f"| {it['fam']} {it['wt']} | {it['size']:g} | {it['text'].replace('|', '/')} | {b[0]:.1f}, {r['adv']:.1f}, {da:+.1f} | {b[2]:.1f}, {end:.1f}, {dr:+.1f} | {b[3]:.1f}, {r['top']:.1f} | {b[4]:.1f}, {r['bot']:.1f} |")
    worst.sort(reverse=True)
    summary = [f'{len(rendered)} of {len(items)} strings rendered and measured. Largest differences in the right end (rendered minus board): ' +
               '; '.join(f'"{w[2]}" {w[3]:g} px {w[5]:+.1f}' for w in worst[:6]) + '. ' +
               f'Strings within 1 px on advance and ink right: {sum(1 for w in worst if w[0] <= 1 and w[1] <= 1)}; within 2 px: {sum(1 for w in worst if w[0] <= 2 and w[1] <= 2)}.', '']
    md[4:4] = summary
    open(os.path.join(OUT, 'WIDTHS.md'), 'w').write('\n'.join(md) + '\n')
    print(f'{len(rendered)} rendered; {len(rows)} tight pairs; {len(under)} new failures; lab/kit-type/WIDTHS.md')
    for c, l in under:
        print('UNDER 12', c, '|', l)


if __name__ == '__main__':
    {'record': record, 'check': check}[sys.argv[1]]()
