import sys; sys.path.insert(0, sys.argv[1])
import numpy as np, grab
lab = sys.argv[2]
def lin(c):
    c = c/255.0
    return np.where(c<=0.04045, c/12.92, ((c+0.055)/1.055)**2.4)
def rl(rgb): 
    r,g,b = lin(np.asarray(rgb,float)); return 0.2126*r+0.7152*g+0.0722*b
def contrast(scene, name, box, t, off=0.0, dark_text=False):
    clip = f"{lab}/{scene}/clip-60.mp4"
    img = grab.at(clip, t-off).astype(float)
    x0,x1,y0,y1 = box; sub = img[y0:y1,x0:x1].reshape(-1,3)
    L = 0.2126*sub[:,0]+0.7152*sub[:,1]+0.0722*sub[:,2]
    # text core: the brightest 1.5% of pixels (need solid glyph cores); background: median & also the brightest quartile of the non-text (worst case)
    order = np.argsort(L)
    k = max(8, int(0.012*len(L)))
    txt = sub[order[-k:]].mean(axis=0)
    bg_med = sub[order[:int(0.5*len(L))]].mean(axis=0)
    # worst-case bg: 75th percentile of the darker 80%
    bgw = sub[order[int(0.70*len(L)):int(0.80*len(L))]].mean(axis=0)
    c1 = (rl(txt)+0.05)/(rl(bg_med)+0.05); 
    print(f"{scene} {name:36s} t={t:6.2f} text rgb {tuple(int(v) for v in txt)} bg rgb {tuple(int(v) for v in bg_med)} ratio {c1:.1f}:1")
s1='s01-cold-open'; s2='s02-title'; s3='s03-promise'; s4='s04-recall'
contrast(s1,'kicker (ink-2)',(120,750,84,114),2.0)
contrast(s1,'copy ? (ink-2)',(1428,1462,326,378),2.0)
contrast(s1,'+6 semitones',(1424,1640,424,462),9.0)
contrast(s1,'a different tune? (ink-2 on rows)',(352,622,318,350),11.8)
contrast(s1,'a different tune? at F-lift',(238,562,276,318),20.0)
contrast(s1,'pill 1 text',(700,970,628,664),20.0)
contrast(s1,'pill 2 text',(700,1112,698,734),20.0)
contrast(s1,'neq 3 on plate',(690,718,418,450),29.9)
contrast(s1,'no note the same',(238,572,276,318),30.2)
contrast(s1,'hook line 1',(424,1497,84,144),33.0)
contrast(s1,'hook line 2',(661,1262,156,204),36.0)
contrast(s1,'every gap the same',(238,620,336,384),38.5)
contrast(s1,'pill 1 text after dim',(700,970,628,664),38.5)
contrast(s2,'LESSON 06 kicker',(860,1060,124,154),42.2,off=40.7)
contrast(s2,'Intervals',(690,1232,200,336),42.2,off=40.7)
contrast(s2,'the distance between notes',(566,1356,376,446),42.2,off=40.7)
contrast(s2,'Find Your Pitch',(798,1122,472,514),42.2,off=40.7)
contrast(s3,'step or leap',(830,1150,545,606),46.5,off=44.3)
contrast(s3,'intervals by tunes (on rows)',(700,1195,214,262),52.6,off=44.3)
contrast(s3,'one phrase (on rows)',(760,1312,568,612),52.6,off=44.3)
contrast(s4,'kicker FROM LESSON 4',(120,425,84,114),56.0,off=53.77)
contrast(s4,'name do (unlit stair)',(466,534,564,602),57.0,off=53.77)
contrast(s4,'name do (LIT stair)',(466,534,564,602),63.0,off=53.77)
contrast(s4,'name mi (LIT stair)',(706,774,564,602),63.0,off=53.77)
contrast(s4,'question',(642,1198,658,700),57.5,off=53.77)
contrast(s4,'? over stair 3',(722,758,362,402),57.8,off=53.77)
contrast(s4,'F# over stair 3',(716,766,360,402),63.0,off=53.77)
contrast(s4,'answer mi = F#',(830,1012,640,700),63.0,off=53.77)
contrast(s4,'the names move with home',(686,1158,716,760),65.0,off=53.77)
contrast(s4,'heading FOUR WORDS (ink-2)',(662,1174,652,678),70.5,off=53.77)
contrast(s4,'chip interval (settled)',(580,734,702,750),70.5,off=53.77)
contrast(s4,'chip transpose (settled)',(1060,1262,702,750),70.9,off=53.77)
