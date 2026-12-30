# 7b2f26 (695), after rows were seen: why double plays pass MLB's with the relay right. First only taken, under two outs, balls had: outs at second of 100 chances, then turned of 100 of those.   python3 -I -W ignore after26.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib26 import *
m=mlb26(); O={a:ours26(a,m) for a in ('t5','t6')}; k=lambda d,p,l,h:(d.bases==1)&(d.outs<2)&(d.end==p)&(d.ev>=l)&(d.ev<h)
for p in P4:
    r=[]
    for l,h in ((0,200),(0,75),(75,90),(90,200)):
        x=m[k(m,p,l,h)]; f=x[x.turn|(x.e=='force_out')]; t='MLB %.1f (%s) x %.0f'%(100*len(f)/len(x),' '.join('%.0f'%(100*(f.y==y).sum()/(x.y==y).sum()) for y in Y),100*f.turn.mean())
        for a,o in O.items(): z=o[k(o,p,l,h)]; g=z[(z.ch==2)&z.code.isin([5,6])]; t+=', %s %.1f x %.0f'%(a,100*len(g)/len(z),100*(g.code==5).mean())
        r.append(t)
    print(nm[p],' | '.join(r))
