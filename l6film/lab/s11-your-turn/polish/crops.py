# Group D polish (LEAD-ANSWERS 133): one sheet of crops from the lab clip's stills, for the hand-back.
#   $S/bin/heavy python3 -I lab/s11-your-turn/polish/crops.py <out.png>      (from the film's root)
import glob
import re
import sys
from PIL import Image, ImageDraw
T0 = 384.225
# (scene t of the still, crop box, label)
C = [(42.775, (200, 60, 1000, 420), '11g F-sing 427.00: "Your turn." (base 220) and "la"'),
     (24.775, (200, 440, 900, 860), '11e band 409.00'), (26.375, (200, 440, 900, 860), '11e band 410.60'),
     (28.175, (200, 440, 900, 860), '11e band 412.40'),
     (50.4, (200, 160, 900, 860), '11h 434.63 landed'), (50.675, (200, 160, 900, 860), '11h 434.90 gliding'),
     (51.6, (200, 160, 900, 860), '11h 435.83 glided'), (17.525, (200, 160, 900, 860), 'swap 1 401.75 wipe'), (17.625, (200, 160, 900, 860), 'swap 1 401.85 wipe'), (32.175, (200, 100, 900, 860), 'swap 2 416.40 wipe'), (50.125, (200, 160, 900, 860), 'swap 3 434.35 wipe')]
ims = []
for t, box, lab in C:
    fs = glob.glob('lab/s11-your-turn/clip-still-*.png')
    f = min((x for x in fs if re.search(r'still-([\d.]+)\.png$', x)), key=lambda x: abs(float(re.search(r'still-([\d.]+)\.png$', x).group(1)) - t))
    im = Image.open(f).convert('RGB').crop(box)
    ims.append((im, lab))
W = max(i.width for i, _ in ims)
sheet = Image.new('RGB', (2 * W + 12, sum(max(ims[k][0].height, ims[k + 1][0].height if k + 1 < len(ims) else 0) + 30 for k in range(0, len(ims), 2))), (0, 0, 0))
d = ImageDraw.Draw(sheet)
y = 0
for k in range(0, len(ims), 2):
    h = 0
    for j, (im, lab) in enumerate(ims[k:k + 2]):
        x = j * (W + 12)
        d.text((x + 4, y + 6), lab, fill=(255, 255, 0))
        sheet.paste(im, (x, y + 26))
        h = max(h, im.height)
    y += h + 30
sheet.save(sys.argv[1])
print(sheet.size)
