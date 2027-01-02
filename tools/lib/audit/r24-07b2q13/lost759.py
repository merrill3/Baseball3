# 7b2q13, before the plan: what the base arms do after lost time with the bases full (where today's race sends the first throw), and the candidate's home first and outs at home worked out on paper from it. Base arms only.   python3 -I -B -W ignore lost759.py > out/lost.txt
import sys,os,json; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2q11')
from lib738 import *
N=json.load(open(H+'/out/numbers.json')); PO={1:'P',2:'C',3:'1B',4:'2B',5:'3B',6:'SS'}; a=pd.concat([ours('joined4'),ours('joined4n')]); a=a[a.occ==7]; sc=np.select([a['diff']>2,a['diff']>0,a['diff']==0,a['diff']>-3],[0,1,2,3],4); i=np.select([a.inning<4,a.inning<7],[0,1],2)
def pr(p,u,k,j): x,y,co=N['plan']['7%d'%u][k][j]; h=N['home'][PO[p]][u]; return (1-co)*h[0]+co*h[2] if p in (3,5) else (1-y)*h[0]+(y-x)*h[1]+x*h[2]
a['pr']=[pr(*t) for t in zip(a.pos,a.outs.astype(int),sc,i)]; a['L']=a.lost>0; T=0
for u in (0,1):
    x=a[a.outs==u]; l=x[x.L]; c=x[~x.L]; h=(l.ch==4); print('%d out: %d plays, lost time %.1f of 100; of those home first %.1f, out at home %.1f | clean: today home first %.1f, by the plan %.1f'%(u,len(x),100*x.L.mean(),100*h.mean(),100*l.hout.mean(),100*(c.ch==4).mean(),100*c.pr.mean()))
    t=x.L.mean()*h.mean()+(1-x.L.mean())*c.pr.mean(); o=x.L.mean()*l.hout.mean()+(1-x.L.mean())*c.pr.mean()*N['got']*.97; T+=o*len(x); print('   on paper, all plays: home first %.1f of 100, out at home %.1f'%(100*t,100*o))
print('on paper, outs at home a league-season: %.0f (MLB 104.5 (6.7)); loaded plays a season %.0f (MLB %.0f)'%(T/8*30/28,len(a)/8*30/28,1527/3*30/29))
