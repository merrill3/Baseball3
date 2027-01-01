# 7b2f43: looked at AFTER the rows: pitcher's and catcher's shares by steepness and speed (does the catcher's pooled pin cancel?).   python3 -I -W ignore after43.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib43 import *
m=M(); o=O(m); T=[(-50.5,-35.5,'-50:-36'),(-65.5,-50.5,'-65:-51'),(-91,-65.5,'-66 up')]
for a,b,t in T:
    print(t,' | '.join('%d-%d n %d %d: P %.0f %.0f, C %.1f (%.1f) %.1f (%.1f)'%(c,d,len(x),len(z),sh(x,x.who==0)[0],sh(z,z.who==0)[0],*sh(x,x.who==1)[:2],*sh(z,z.who==1)[:2]) for c,d in ((0,45),(45,55),(55,65),(65,85)) for x,z in [[q[(q.la>a)&(q.la<=b)&(q.ev>=c)&(q.ev<d)] for q in (m,o)]]))
