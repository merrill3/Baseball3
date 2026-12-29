# 7b2y2: G11, 614's gated rows with the lever on less without, the same seeds, against the error of the pair (the seasons' own differences over the root of their number, or the counting of the two together, the larger).   python3 -W ignore g11.py SAVED.json SEED ..      (SAVED: read614.py's SAVE)
import sys,re,json,os,numpy as np,pandas as pd; H=os.path.dirname(os.path.abspath(__file__)); S=[int(x) for x in sys.argv[2:]]; d=pd.read_json(sys.argv[1]); d.columns=[str(c) for c in d.columns]
src=open(H+'/../r24-07b2q2/gates.py').read(); u=None
for m in (r'(?ms)^u=lambda.*?(?=^def t\()',): exec(re.search(m,src).group(0))
rows=[(n,w) for n,k,f,m,w,o in R if m is not None]+[(n,None) for n in ('B7 gaps','B7 center','B8 gaps','B8 center','K1 share','K2 share','first out at third, on 12','first out at third, on 123','first out at home, on 123','on 12: double plays','on 123: double plays','on 1: double plays','all: runner only','on 123: hits','infield','errors')]
col=[c for c in d.columns]; key=lambda a,s:[c for c in col if a in c and str(s) in c][0]
for i in (1,2):
    for c in col: d.loc['K%d share'%i,c]=100*d.loc['K%d out'%i,c]/d.loc['K%d tried'%i,c]
if __name__=='__main__':
    print('\nG11. 614\'s gated rows: with the lever less without it (error of the pair), errors off; by seed'); out=[]
    for n,_ in rows:
        a=np.array([d.loc[n,key('err-',s)] for s in S],float); b=np.array([d.loc[n,key('hbfw2-',s)] for s in S],float); q=a-b; e=max(q.std(ddof=1)/len(S)**.5,((a.var(ddof=1)+b.var(ddof=1))/len(S))**.5); z=abs(q.mean())/max(e,1e-12); free=n in ('all: runner only','errors'); out.append((n,z,free)); print('  %-34s %7.3f %7.3f  %+.3f (%.3f)  %.1f %s  %s'%(n,a.mean(),b.mean(),q.mean(),e,z,'read' if free else 'past two errors' if z>2 else '',' '.join('%+.2f'%v for v in q)))
    k=[n for n,z,f in out if z>2 and not f]; m=sum(not f for *_,f in out); print('  %d rows judged, %d past two errors: %s'%(m,len(k),', '.join(k) or 'none')); print('  no throw home with .12 s or less: %d'%sum(d.loc['home throws, .12 s or less',key('err-',s)] for s in S))
