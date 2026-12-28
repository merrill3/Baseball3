# 7b2p (552), paper: who is missing from MLB's steps? The gates take pitchers with 50 pitches of the kind. The step by how often it is thrown, and by whether he throws the kind again next season.   python3 -W ignore survive52.py
import sys,numpy as np,pandas as pd; sys.path.insert(0,'../r24-07d'); from split import load,table,KD
d=load('mlb'); a,gap,G=table(d); S=a.assign(st=a.r-a.n*a.A).groupby(['id','k'])[['st','n']].sum().reset_index(); S['s']=S.st/S.n; S['p']=S.id//10000; S['y']=S.id%10000; f=lambda x:'%s (%d)'%(' '.join('%.1f'%v for v in np.percentile(x,[10,50,90])),len(x))
for k in range(1,8):
    x=S[S.k==k]; b=x[x.n>=50]; nx=set(zip(b.p,b.y-1)); e=b[b.y<2026]; ag=np.array([(p,y) in nx for p,y in zip(e.p,e.y)])
    print('%-8s 10 50 90, thrown 10 to 49 times %s | 50 to 199 %s | 200 up %s | throws it again next season %s | does not %s | pitches of the kind under 50: %.1f of 100'%(KD[k],f(x[(x.n>=10)&(x.n<50)].s),f(b[b.n<200].s),f(b[b.n>=200].s),f(e.s[ag]),f(e.s[~ag]),100*x[x.n<50].n.sum()/x.n.sum()))
