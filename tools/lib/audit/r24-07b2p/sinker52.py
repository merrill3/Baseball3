# 7b2p (552), paper: a pitcher's own fastball is his four-seamers and lifted sinkers together, so a sinker's own offset x reads as x times his share of four-seamers. What spread must be built for MLB's to be read?   python3 -W ignore sinker52.py v1
import sys,json,numpy as np,pandas as pd; sys.path.insert(0,'../r24-07d'); from split import load,table; from shape52 import lean,P
Z=json.load(open('/root/w/z.json')); M=pd.read_pickle('/root/w/v/g-mlb.pkl')['v']; print('MLB       ',np.round([M['step sinker %d'%p] for p in P],2))
d=load(sys.argv[1]); a,gap,G=table(d); m=a[a.k<2].groupby(['id','k']).n.sum().unstack().fillna(0); m=m[m[1]>=50]; f=(m[0]/(m[0]+m[1])).values; z=np.array([Z[str(i)]['SI'] for i in m.index//10000]); S=pd.read_pickle('/root/w/v/g-%s.pkl'%sys.argv[1])['x']['S']; s=S[S.k==1].set_index('id').s.reindex(m.index).values; print('played .27',np.round(np.percentile(s,P),2))
b=.27*lean(z,.2); n=s-f*b; print('his share of four-seamers among fastballs, 10 25 50 75 90:',np.round(np.percentile(f,P),2))
for sd in (.27,.35,.4,.45,.5,.55,.6): print('built %.2f '%sd,np.round(np.percentile(n+f*sd*lean(z,.2),P),2),'sd %.2f'%(n+f*sd*lean(z,.2)).std())
