import sys; sys.path.insert(0, sys.argv[1])
import numpy as np, grab
lab = sys.argv[2]
def land(scene, name, box, t_exp, pre=0.35, post=0.75, kind='in', off=0.0):
    """box=(x0,x1,y0,y1) screen px; t_exp in film time; off = scene start"""
    clip = f"{lab}/{scene}/clip-60.mp4"
    ts = t_exp - off
    n0 = max(0, round((ts-pre)*60)); n1 = round((ts+post)*60)
    fr = grab.frames(clip, n0, n1)
    ns = sorted(fr)
    x0,x1,y0,y1 = box
    L = np.array([grab.luma(fr[n][y0:y1,x0:x1]) for n in ns])
    ref0 = L[0]; ref1 = L[-1]
    # per-pixel mask: pixels that end up changed by >18 between first and last frame
    m = np.abs(ref1-ref0) > 18
    if m.sum() < 20:
        print(f"{scene} {name:34s} exp {t_exp:6.2f}: NO CHANGE in box (mask {int(m.sum())} px)"); return
    prog = np.array([((l-ref0)[m]/(ref1-ref0)[m]).mean() for l in L])
    # onset: first frame prog > 0.04 ; done: first frame prog >= 0.96
    on = next((i for i,p in enumerate(prog) if p > 0.04), None)
    dn = next((i for i,p in enumerate(prog) if p >= 0.96), None)
    t_on = ns[on]/60 + off if on is not None else None
    t_dn = ns[dn]/60 + off if dn is not None else None
    # linearity of the fade: max deviation of prog from straight line between on-1 and dn
    lin = ''
    if on is not None and dn is not None and dn-on >= 3:
        seg = prog[on-1:dn+1]; ideal = np.linspace(seg[0], seg[-1], len(seg)); lin = f"max dev from linear {np.abs(seg-ideal).max():.2f}"
    # first frame shown is on-1 "before"; the mark's first visible frame is `on`
    print(f"{scene} {name:34s} exp {t_exp:6.2f}: first seen {t_on:.3f} ({(t_on-t_exp)*1000:+.0f} ms), full {t_dn if t_dn is None else round(t_dn,3)}, fade {None if t_dn is None else round(t_dn-t_on+1/60,3)} s; {lin}; mask {int(m.sum())} px")
    return prog
s1='s01-cold-open'; s3='s03-promise'; s4='s04-recall'
land(s1,'kicker leaves',(120,750,84,114),4.40,post=0.5)
land(s1,'arrow 1 rises',(414,427,596,716),5.53,post=0.8)
land(s1,'arrow 7 rises',(1374,1387,386,506),5.53+0.48,post=0.8)
land(s1,'+6 semitones',(1420,1645,424,462),6.83)
land(s1,'a different tune?',(350,626,314,362),10.88)
land(s1,'pill Some of the notes',(674,992,614,678),17.66)
land(s1,'pill The gaps between',(674,1137,684,748),18.95)
land(s1,'guess fades',(236,560,270,330),22.72,post=0.5)
land(s1,'neq 1',(303,337,668,704),28.59)
land(s1,'neq 7',(1455,1489,416,452),28.59+0.36)
land(s1,'no note the same',(236,575,272,318),29.43)
land(s1,'+6 semitones leaves',(1522,1785,395,450),30.50,post=0.6)
land(s1,'hook line 1',(420,1500,78,150),30.79)
land(s1,'? leaves',(1528,1578,284,352),31.11,post=0.6)
land(s1,'hook line 2',(655,1265,150,208),34.66)
land(s1,'check on pill 2',(634,672,698,734),36.98)
land(s1,'gold pair 1 (moved seg 1)',(350,480,566,582),36.98)
land(s1,'gold pair 6 (moved seg 6)',(1310,1440,262,310),36.98+0.5)
land(s1,'every gap the same',(236,622,332,388),37.59)
land(s1,'statements fade',(236,622,272,388),39.60,post=0.5)
land(s1,'pills fade',(674,1137,614,748),39.60,post=0.5)
land(s3,'step or leap',(830,1155,545,608),45.71,off=44.30)
land(s3,'intervals by tunes you know',(725,1377,150,212),47.94,off=44.30)
land(s3,'one phrase · two starting notes',(760,1350,572,622),50.86,off=44.30)
land(s3,'second start ghost',(390,450,490,550),51.96,off=44.30)
land(s3,'labels leave',(690,1320,205,250),53.20,off=44.30,post=0.5)
land(s4,'kicker FROM LESSON 4',(120,425,84,114),53.77,off=53.77,pre=0.0)
land(s4,'tune line fades',(600,720,420,600),53.80,off=53.77,pre=0.03,post=0.6)
land(s4,'stair 1 rises',(444,556,537,611),54.20,off=53.77)
land(s4,'stair 8 rises',(1284,1396,177,611),54.20+0.56,off=53.77,post=0.9)
land(s4,'D + house',(405,535,462,526),55.52,off=53.77)
land(s4,'question',(640,1200,650,702),56.32,off=53.77)
land(s4,'? over stair 3',(718,762,358,402),57.09,off=53.77)
land(s4,'? to F# switch',(700,780,350,404),60.05,off=53.77)
land(s4,'stair 3 lights',(690,790,420,540),60.05,off=53.77)
land(s4,'question to answer switch',(640,1200,630,702),60.45,off=53.77)
land(s4,'stair 1 lights',(450,550,540,560),61.14,off=53.77)
land(s4,'E lands / stair 2 lights',(596,644,422,464),61.90,off=53.77)
land(s4,'names move with home',(684,1160,712,762),64.12,off=53.77)
land(s4,'house lights',(470,530,468,522),65.05,off=53.77)
land(s4,'answer leaves',(684,1160,630,762),65.70,off=53.77,post=0.45)
land(s4,'heading FOUR WORDS',(660,1176,648,680),66.10,off=53.77)
