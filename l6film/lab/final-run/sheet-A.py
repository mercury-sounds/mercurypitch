"""Part A's contact sheet of the final passes (S1 to S11): frames decoded from the chunks with their alpha, over the
room's obsidian, Tavi mirrored as the scenes show her; each tile labelled with its film time and what it shows.
  python3 -I lab/final-run/sheet-A.py      writes lab/final-run/passes-sheet-A.png (run through the heavy helper)"""
import json, os, subprocess, tempfile
import numpy as np
from PIL import Image, ImageDraw
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SH = {p: json.load(open(os.path.join(R, 'merc/shots', p + '.json'))) for p in ('m01-blue', 'm01-orange', 'm-blue', 'm-orange')}
BG = (13, 17, 23)
def chunk(pid, t):
    s = SH[pid]; i = round(t * s['fps']) - round(s['filmStart'] * s['fps'])
    for c in s.get('chunks') or [{'id': pid, 'from': 0, 'to': round(s['duration'] * s['fps'])}]:
        if c['from'] <= i <= c['to'] and c.get('scene', 's01')[:3] <= 's11':
            return c['id'], i - c['from']
    raise ValueError((pid, t))
def frame(pid, t):
    cid, k = chunk(pid, t)
    with tempfile.TemporaryDirectory() as d:
        out = os.path.join(d, 'f.png')
        subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-c:v', 'libvpx-vp9', '-i', os.path.join(R, 'assets/merc', cid + '-merc.webm'),
                        '-vf', f'select=eq(n\\,{k})', '-frames:v', '1', '-pix_fmt', 'rgba', out], check=True)
        im = Image.open(out).convert('RGBA')
    if 'orange' in pid:
        im = im.transpose(Image.FLIP_LEFT_RIGHT)
    bg = Image.new('RGBA', im.size, BG + (255,)); bg.alpha_composite(im)
    return bg.convert('RGB'), cid, k
C = json.load(open(os.path.join(R, 'cues.json')))['cues']
ROWS = [
  ('S1: Merc sings line-c, breath in first (0.45 to 0.60)', [('m01-blue', 0.40, 'before'), ('m01-blue', 0.53, 'breath'), ('m01-blue', 0.75, 'note'), ('m01-orange', 0.75, 'Tavi idle')]),
  ('S3: the leap in, both together (54.23)', [('m-blue', 54.25, 'Merc crouch'), ('m-blue', 54.55, 'air'), ('m-blue', 55.10, 'landed'), ('m-orange', 54.55, 'Tavi air')]),
  ('S4: Merc talks b4a (55.61); Tavi turns to him', [('m-blue', 55.50, 'breath in'), ('m-blue', 56.30, 'talk'), ('m-blue', 57.00, 'talk'), ('m-orange', 56.30, 'Tavi listen')]),
  ('S5: breath in before `shape` (Merc, 94.525)', [('m-blue', 94.45, 'before'), ('m-blue', 94.60, 'breath'), ('m-blue', 94.80, 'note'), ('m-orange', 94.80, 'Tavi idle')]),
  ('S9: Tavi breathes in before `octave` (373.655)', [('m-orange', 373.58, 'before'), ('m-orange', 373.73, 'breath'), ('m-orange', 373.95, 'her A'), ('m-blue', 373.73, 'Merc')]),
  ('S10/S11: the duet, `sing-d` (both breathe in at 407.77)', [('m-blue', 407.72, 'Merc before'), ('m-blue', 407.85, 'Merc breath'), ('m-orange', 407.85, 'Tavi breath'), ('m-orange', 408.10, 'Tavi note')]),
  ('mid-scene, one a scene: S6, S7, S8, S11', [('m-blue', 150.0, 'S6'), ('m-orange', 210.0, 'S7'), ('m-blue', 270.0, 'S8'), ('m-orange', 440.0, 'S11')]),
]
W = 225; PAD = 8; LH = 22
img = Image.new('RGB', (PAD + 4 * (W + PAD), sum(LH + W + 18 + PAD for _ in ROWS) + PAD), (30, 30, 34))
dr = ImageDraw.Draw(img); y = PAD
for title, cells in ROWS:
    dr.text((PAD, y + 4), title, fill=(230, 230, 230)); y += LH
    for j, (pid, t, what) in enumerate(cells):
        f, cid, k = frame(pid, t)
        x = PAD + j * (W + PAD); img.paste(f.resize((W, W)), (x, y))
        dr.text((x, y + W + 2), f'{t:.2f} {what} ({cid} f{k})', fill=(200, 200, 200))
    y += W + 18 + PAD
out = os.path.join(R, 'lab/final-run/passes-sheet-A.png'); img.save(out); print(out, img.size)
