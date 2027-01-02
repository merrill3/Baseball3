# 7b2f58 (748): MLB's doubled-off plays a league-season by who caught it, which base, own foot or throw, and launch; the paper's count beside it.   python3 -I -B -W ignore parts.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib58 import *
m=load(); T=tell('parts.txt'); P,_=fit(m); q,o,_=chance(m,P,True); own=((m.men==1)|((m.men>1)&(m['last']==m.who))).values; lo=(m.la<10).values; G={1:'pitcher',3:'first',4:'second',5:'third',6:'short'}
T('plays a season, MLB / paper, own foot then throw, by base first, second, third'); tot=np.zeros((2,2))
for nm,z in (('under 10',lo),('10 to 25',~lo)):
    for w,n in G.items():
        s=z&(m.who==w).values; L=[]
        for k in (1,2,3):
            d=m['db%d'%k].values.astype(bool); L.append('%d+%d / %d+%d'%tuple(np.round([(s&d&own).sum()/3,(s&d&~own).sum()/3,q[s&o[:,k-1],k-1].sum()/3,q[s&~o[:,k-1],k-1].sum()/3]))) 
        T('%-9s %-8s catches %4d | %s'%(nm,n,round(s.sum()/3),' | '.join(L)))
    T('  %s all: MLB %.0f, paper %.0f a season'%(nm,m['any'].values[z].sum()/3,q[z].sum()/3))
