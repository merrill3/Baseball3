# 7b2f10 (654), part 3: where the whole spread of starts comes from, on the positioning pages (road times up): the hitter himself (the same hitter in different parks, so before different clubs), the club (different hitters in one park and season: its habit, its men or its camera), the club for that hitter (what a hitter-and-club's middle holds beyond both; the day too), and what is left inside. sd in feet.   python3 -I -W ignore choice10.py   (after pair10.py READ, which writes hp10r.pkl)
import sys; sys.path.insert(0,'.'); from scat10 import *
h=pd.read_pickle('/root/w/hp10r.pkl'); f=lambda v:max(v,0)**.5
def cov(v,big,small):   # mean product of two draws alike in `big`, unlike in `small`
    B=pd.factorize(big)[0]; S=pd.factorize(pd.Series(big.astype(str).values)+'/'+small.astype(str).values)[0]; n=(np.bincount(B)**2.).sum()-(np.bincount(S)**2.).sum(); return ((np.bincount(B,v)**2).sum()-(np.bincount(S,v)**2).sum())/n
print('sd across; deep, feet, about the side\'s mean with those men on: whole | the hitter | the club | the club for that hitter, or the day | left (squares out, simple way)')
for s in ('0','1','27'):
    for p in (5,6,4,3):
        for R in (True,False):
            q=h[(h.st==s)&(h.pos==p)&(h.R==R)].copy(); mx,my=q.x.mean(),q.yy.mean(); th=np.degrees(np.arctan2(q.x,q.yy)); r=np.hypot(q.x,q.yy); O=[]
            for v in (np.radians(th-th.mean())*r.mean(),r-r.mean()):
                v=v.values; ys=q.y.astype(str); V=(v*v).mean(); inb=V-within(v-pd.Series(v).groupby(q.g.values).transform('mean').values,q.g.values); hi=cov(v,(ys+'-'+q.bat.astype(str)),q.ven); cl=cov(v,(ys+'-'+q.ven.astype(str)),q.bat); O.append((V-CV,hi,cl,inb-hi-cl,V-inb-CV))
            print('  %-10s %-6s v %-5s n %6d: %s'%(ST[s],PO[p],'right' if R else 'left',len(q),' | '.join('%4.1f; %4.1f'%(f(a),f(d)) for a,d in zip(*O))))
