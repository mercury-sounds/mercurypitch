# grab.py CLIP OUT.png t1 t2 t3 t4 : 2x2 montage of frames (half size) stamped with time; or crop mode
import sys, subprocess, io
from PIL import Image, ImageDraw
clip, out, *ts = sys.argv[1:]
crop = None
if ts and ts[0].startswith('crop='):
    crop = tuple(int(v) for v in ts[0][5:].split(',')); ts = ts[1:]
def frame(t):
    r = subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',clip,'-frames:v','1','-f','image2pipe','-vcodec','png','-'],capture_output=True)
    return Image.open(io.BytesIO(r.stdout)).convert('RGB')
ims = [frame(t) for t in ts]
if crop:
    x,y,w,h = crop
    ims = [im.crop((x,y,x+w,y+h)) for im in ims]
    cols = 2 if len(ims) > 1 else 1
    rows = (len(ims)+cols-1)//cols
    W_, H_ = ims[0].size
    sheet = Image.new('RGB',(W_*cols,H_*rows))
    for i,im in enumerate(ims):
        d = ImageDraw.Draw(im); d.rectangle((0,0,90,22),fill=(0,0,0)); d.text((4,4),f'{float(ts[i]):.3f}',fill=(255,255,0))
        sheet.paste(im,((i%cols)*W_,(i//cols)*H_))
else:
    sheet = Image.new('RGB',(1920,540*((len(ims)+1)//2)))
    for i,im in enumerate(ims):
        im = im.resize((960,540)); d = ImageDraw.Draw(im); d.rectangle((0,0,90,22),fill=(0,0,0)); d.text((4,4),f'{float(ts[i]):.3f}',fill=(255,255,0))
        sheet.paste(im,((i%2)*960,(i//2)*540))
sheet.save(out)
