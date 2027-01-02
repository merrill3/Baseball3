# 7b2g4g (752), chosen after part 4 was seen: are MLB's soft fouls filled-in values?   python3 -I -B -W ignore after1.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib752 import *
f=fouls(); f=f[~f.high]; b=mlb(); b=b[~b.high]
for n,q in (('fouls',f),('in play',b)):
    t=q[q.ev.notna()&q.la.notna()]; c=t.groupby([t.ev,t.la]).size().sort_values(ascending=False); i=t.set_index(['ev','la']).index; top=c[c>25*c.median()] if len(c) else c; r=pd.Series(c.reindex(i).values,index=t.index); med=r.median()
    print('MLB',n,len(t),'| exit speed and launch pairs: the most common held by',c.head(10).tolist(),'balls; median pair of a ball holds %d'%med)
    a=t[r.values<=8*med]; L=np.digitize(t.la,[10,25,50]); La=np.digitize(a.la,[10,25,50]); print('   exit speed 25, 50, 75, 90 at launch under 10, 10 to 25, 25 to 50, 50 up:',' | '.join(T(np.percentile(t.ev[L==j],[25,50,75,90])) for j in range(4)),'\n   with pairs held by over 8 times that left out (%.2f of 100):'%(100*(1-len(a)/len(t))),' | '.join(T(np.percentile(a.ev[La==j],[25,50,75,90])) for j in range(4)))
    g=t[t.bs.notna()&(t.bs>=50)]; u=t[~(t.bs>=50)]; print('   median exit speed, bat speed 50 up: %.1f (n %d), without one: %.1f (n %d)'%(g.ev.median(),len(g),u.ev.median(),len(u)))
