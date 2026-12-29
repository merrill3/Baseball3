# 7b2u2: both sides' tables and the cells, for cells659.py, fit659.py, judge659.py. Tries made on a full count with under two out are left out of T and of the chances' tries (drop=1); chances are unchanged.
import os,pickle,numpy as np,pandas as pd,functools
from concurrent.futures import ProcessPoolExecutor as Pool
H=os.path.dirname(os.path.abspath(__file__)); SM=(2024,2025,2026)
SRC=open(H+'/../r24-07b2u/ours658.py').read().split("if __name__")[0]; assert SRC.count("'/root/w/r658/hbfw2-%d.st'%y")==1
def _one(f,y): g={}; exec(SRC.replace("'/root/w/r658/hbfw2-%d.st'%y",repr(f)),g); return g['one'](y)
def ours(D,arm,S):
    with Pool(4) as p: z=list(p.map(_one,['%s/%s-%d.st'%(D,arm,s) for s in S],S))
    P,C,T=[pd.concat([x[i] for x in z],ignore_index=True) for i in (0,1,2)]; return dict(P=P,C=C,T=T,S=tuple(S))
def mlb(): return dict(pickle.load(open('/root/w/M.pkl','rb')),S=SM)
SC=['-4 or worse','-3,-2','-1','level','+1','+2,+3','+4 or more']
def state(d): d['sc']=np.digitize(d.lead,[-3.5,-1.5,-.5,.5,1.5,3.5]); d['late']=(d.inn>=7)*1; return d
def prep(D,drop=1):
    T=D['T'][D['T'].code.isin(['SB','CS','POCS'])&D['T'].base.isin([1,2])].reset_index(drop=True); D['Tall']=T; f=(T.b==3)&(T.s==2)&(T.outs<2); D['T']=state(T[~f].reset_index(drop=True) if drop else T.copy())
    C=D['C'][D['C'].base.isin([1,2])].drop(columns=['tr','o']); g=D['T'].groupby(['pa','base','who']).agg(tr=('out','size'),o=('out','max')).reset_index(); C=C.merge(g,how='left',on=['pa','base','who']); C['tr']=(C.tr>0)*1; C['o']=C.o.fillna(0); D['C']=state(C); return D
def rate(y,x,S):      # of 100, its error (counting's or the seasons' own, the larger), by season: cells.py's
    n=len(x)
    if not n: return np.nan,np.nan,[np.nan]*len(S),0
    p=x.mean(); e=np.sqrt(max(p*(1-p),1e-9)/n); g=x.groupby(y).mean().reindex(S); s=g.std()/len(S)**.5 if g.notna().all() else 0
    return 100*p,100*max(e,s),[100*q for q in g],n
def masks(d):         # the fitted cells, in the lever's own order
    m={}
    for i in range(3): m['outs %d'%i]=d.outs==i
    for i in range(7): m['score '+SC[i]]=d.sc==i
    for i in range(7): m['7th on, '+SC[i]]=(d.sc==i)&(d.late==1)
    m['right-hander']=d.left==0; m['left-hander']=d.left==1; return m
FIT=[('second',k) for k in masks(pd.DataFrame(dict(outs=[0],sc=[0],late=[0],left=[0])))]+[('third',k) for k in ('outs 0','outs 1','outs 2','right-hander','left-hander')]
def fitted(D):        # {(base, cell): rate()}, and the two in all
    r={}
    for b,n in ((1,'second'),(2,'third')):
        c=D['C'][D['C'].base==b]; m=masks(c)
        for q,k in FIT:
            if q==n: r[q,k]=rate(c.y[m[k]],c.tr[m[k]],D['S'])
        r[n,'all']=rate(c.y,c.tr,D['S'])
    t=D['Tall'][D['Tall'].base==1]; r['second','outs of 100 tries']=rate(t.y,t.out,D['S']); return r
def show(M,O,keys,out=print):
    z={}
    out('  %-7s %-18s | %-28s | %-7s %-7s | %-15s | %s'%('','','MLB (error) by year','ours','(error)','off, in errors','our seasons, lowest to highest'))
    for k in keys:
        a,b=M[k],O[k]; e=(a[1]**2+b[1]**2)**.5; z[k]=(b[0]-a[0])/e; out('  %-7s %-18s | %5.2f (%.2f) %-15s | %5.2f   (%.2f)  | %+5.2f  %+4.1f %-3s | %.2f to %.2f'%(*k,a[0],a[1],' '.join('%.2f'%q for q in a[2]),b[0],b[1],b[0]-a[0],z[k],'***' if abs(z[k])>3 else '**' if abs(z[k])>2 else '',min(b[2]),max(b[2])))
    return z
