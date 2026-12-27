# 7b2f (543): balls hit nearly at an infielder (within 5 ft of his spot, sideways): outs, errors, hits he has and hits past him, of 100, by exit speed and position; MLB's plays (Savant; what a hit was from the plays joined to the search files) and MLB's balls through our field.   python3 -W ignore near.py ARM [FEET=5]
from lib43 import *
n=sys.argv[1]; W=float(sys.argv[2]) if len(sys.argv)>2 else 5; A=sav(); O=asked(toss(n)); j=pd.read_pickle('/root/w/j.pkl'); j=j[j.y<2026].copy(); j['ev']=j.mph; j['out']=j.out==1; j=feet(j,[j.sx+7,j.sy-6.5,j.ix+7,j.iy-6.5]); j['thru']=j.hit_location>=7
E=[70,80,85,90,94,98,102,106,125]; print('exit speed from      ',s4(E[:-1]))
for p in (5,3,6,4):
    for t,d in (('MLB',A),(n,O)):
        d=d[(d.pos==p)&(d.feet.abs()<W)]; k=pd.cut(d.ev,E,labels=False,right=False); g=lambda v:(100.*v).groupby(k).mean().reindex(range(8)); h=g(d.hit>0); e=g(d.err>0)
        if t=='MLB': q=j[(j.pos==p)&(j.feet.abs()<W)&(j.hit==1)]; sh=q.thru.groupby(pd.cut(q.ev,E,labels=False,right=False)).mean().reindex(range(8)); past=h*sh
        else: past=g(d.thru)
        print('%s %-5s outs %s | errors %s | hit he has %s | past him %s | depth %.0f, n %s'%(PN[p],t,s4(g(d.out)),s4(e),s4(h-past),s4(past),d.deep.mean(),s4(d.groupby(k).size(),'%5d')))
