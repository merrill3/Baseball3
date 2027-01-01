# 7b2g4b (731): the proof. Balls in play a game, both sides; then our own swings through the bench against our own recorded directions. No MLB ball goes through the rule here.   python3 -I -W ignore proof.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib731 import *
m,a=mlb(),ours(True); a=a[(a.game>=0)|(a.off.abs()>89)]; o=a[a.res==2].reset_index(drop=True)
for t,d in (('MLB',m),('ours',o)): print('%-4s balls in play a game: %s'%(t,' '.join('%d: %.2f'%(y,len(q)/q.game.nunique()) for y,q in d.groupby('y'))))
k=m[m.la.notna()&m.ev.notna()]; c=k[['la','ev']].value_counts(); print('MLB: the commonest pair of launch and exit speed holds %d balls, the next %d, %d (filled-in readings would pile up)'%tuple(c.values[:3]))
l=a[(a.la<10)].reset_index(drop=True); _,q=bench(l,[{}],1,False,l.path,l.wild); print('(a) every touched low ball sent off, fouls in, one draw: off the bat, 10 25 50 75 90')
for lo,hi,n in B3: i=((l.ev>=lo)&(l.ev<hi)).values; print('  %-9s n %6d recorded %s | bench %s'%(n,i.sum(),T(np.percentile(l.off[i],Q),'%6.2f'),T(np.percentile(q[0][i],Q),'%6.2f')))
g=o[(o.la<10)|(o.la>=25)].reset_index(drop=True); b,_=bench(g,[{}],4,True,g.path,g.wild); z,_=bench(g,[{}],4,True); i=g.la<10; print('aimed and fielded, the same fair low ball: middle difference %.2f, 10 and 90 %s; fouls aimed inside the lines %.3f, fair aimed outside %.3f'%((np.median(g.p[i]-g.aim[i]),T(np.percentile(g.p[i]-g.aim[i],[10,90])),(l.aim[l.res==1].abs()<45).mean(),(o.aim[o.la<10].abs()>45).mean()))); w=0
for L,(x,y) in (('low',(-99,10)),('25 up',(25,99))):
    for R,s in S2:
        for lo,hi,n in (B3 if L=='low' else ((-99,199,'all'),)):
            i=((g.la>=x)&(g.la<y)&(g.R==R)&(g.ev>=lo)&(g.ev<hi)).values; r,e=marks(g.p.values[i],g.y.values[i]); u=marks(b[0][:,i],g.y.values[i])[0]; v=marks(z[0][:,i],g.y.values[i])[0]; print('(b,c) %-5s %-5s %-9s n %6d fielded %s (%s) | bench less it %s | path 0, scatter 1 %s'%(L,s,n,i.sum(),T(r),T(e,'%.1f'),T(u-r,'%+.1f'),T(v-r,'%+.1f')))
print('(d) the same balls, 10 25 50 75 90: fielded | their own recorded aim | the bench. Aim less fielded is the flight\'s own part, which the bench leaves out')
for L,i in (('low, 95 up',((g.la<10)&(g.ev>=95)).values),('low, 95 up, launch under 0',((g.la<0)&(g.ev>=95)).values),('low, 95 up, launch 5 to 10',((g.la>=5)&(g.la<10)&(g.ev>=95)).values),('25 up',(g.la>=25).values)): print('  %-28s n %6d %s | %s | %s | aimed past 45: %.3f'%(L,i.sum(),T(np.percentile(g.p[i],Q)),T(np.percentile(g.aim[i],Q)),T(np.percentile(b[0][:,i],Q)),(g.aim[i].abs()>45).mean()))
