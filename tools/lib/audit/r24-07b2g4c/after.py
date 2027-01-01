# 7b2g4c (734): chosen AFTER parts 1 to 5 were seen: ours with the balls glanced back in; the camera's error drawn on our depth; what the price does to the count of hard low balls.   python3 -I -B -W ignore after.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib734 import *
d=touched(); o=ourtouched(); b=backs(); K=(('all touched',lambda q:q.la>-99),('low',lambda q:q.la<10),('hard low',lambda q:(q.la<10)&(q.ev>=95)))
print('a. both sides, middle depth and direction: MLB | ours by the rule | ours, glanced back in | the glanced alone')
for n,f in K: print('  %-12s'%n,' | '.join('%.1f %.1f'%(q.dep[f(q)].median(),q.ad[f(q)].median()) for q in (d,o,b,b[b.back==1])))
print('b. fair only, hard low: depth MLB %.1f ours %.1f'%tuple(q.dep[q.fair&K[2][1](q)].median() for q in (d,o)))
r=np.random.default_rng(1); n=o.copy(); n['dep']+=r.normal(0,1.9,len(n)); cut=np.percentile(d.dep,[10,30,50,70,90])
print('c. fair low balls by depth (MLB\'s 10 30 50 70 90): share 95 up, mean lost: MLB | ours | ours with 1.9 inches of error drawn on')
for j in range(6): print('  band %d'%(j+1),' | '.join('%.1f %.3f'%(100*(l.ev>=95).mean(),l.lost.mean()) for l in (q[q.fair&(q.la<10)&(np.digitize(q.dep,cut)==j)] for q in (d,o,n))))
for h,s in S2:
    D,O=d[d.fair&(d.la<10)&(d.R==h)],o[o.fair&(o.la<10)&(o.R==h)]; kd,ko=np.clip((D.dep+10)//3,0,24),np.clip((O.dep+10)//3,0,24); pm=(D.ev>=95).groupby(kd).mean(); print('d. %-5s share of fair low balls 95 up: MLB %.1f, ours %.1f, ours with MLB\'s share at each depth %.1f'%(s,100*(D.ev>=95).mean(),100*(O.ev>=95).mean(),100*ko.map(pm).mean()))
