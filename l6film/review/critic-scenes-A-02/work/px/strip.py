# strip.py clip out.png x,y,w,h scale t1 t2 ...: crops at times stacked in a grid with time labels
import subprocess, sys
from PIL import Image, ImageDraw
clip, out, box, sc = sys.argv[1], sys.argv[2], [int(v) for v in sys.argv[3].split(',')], float(sys.argv[4])
ts = sys.argv[5:]
x, y, w, h = box
tw, th = int(w * sc), int(h * sc)
cols = max(1, min(len(ts), 1800 // tw))
rows = (len(ts) + cols - 1) // cols
o = Image.new('RGB', (cols * (tw + 4), rows * (th + 4)), (255, 0, 255))
for i, t in enumerate(ts):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', t, '-i', clip, '-frames:v', '1', '-vf', f'crop={w}:{h}:{x}:{y}', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    im = Image.frombytes('RGB', (w, h), raw).resize((tw, th))
    d = ImageDraw.Draw(im); d.rectangle([0, 0, 60, 14], fill=(0, 0, 0)); d.text((2, 1), t, fill=(255, 255, 0))
    o.paste(im, ((i % cols) * (tw + 4), (i // cols) * (th + 4)))
o.save(out)
