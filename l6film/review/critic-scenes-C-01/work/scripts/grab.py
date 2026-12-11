import sys, subprocess, os
from PIL import Image, ImageDraw
# grab.py clip outprefix cols scale t1,t2,...
clip, out, cols, scale, ts = sys.argv[1], sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), sys.argv[5].split(',')
ims = []
for t in ts:
    fn = f"{out}-{t}.png"
    if not os.path.exists(fn):
        subprocess.run(['ffmpeg','-v','error','-y','-ss',t,'-i',clip,'-frames:v','1',fn], check=True)
    im = Image.open(fn).convert('RGB')
    if scale != 1: im = im.resize((int(im.width*scale), int(im.height*scale)), Image.LANCZOS)
    d = ImageDraw.Draw(im); d.rectangle([0,0,90,22], fill=(0,0,0)); d.text((4,4), t, fill=(255,255,0))
    ims.append(im)
w, h = ims[0].size; rows = (len(ims)+cols-1)//cols
sheet = Image.new('RGB', (w*cols, h*rows))
for i, im in enumerate(ims): sheet.paste(im, ((i%cols)*w, (i//cols)*h))
sheet.save(f"{out}-sheet.png")
print(f"{out}-sheet.png")
