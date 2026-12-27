# 7b2b: how fouls a ball touched differ between hitters (luck out: games in two halves), and their tie to strikeouts and misses.   python3 hitfoul.py NAME=DIR,DIR ..
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
C='game_pk batter swing whiff foul inplay bunt strikes events'.split()
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=C,low_memory=False)
    for c in C[2:-1]: d[c]=pd.to_numeric(d[c],errors='coerce')
    d['u']=d.batter.astype(str)+'|'+(p.split('/')[-1][8:12]+('' if 'ruled' in p else p.split('/')[-2])); return d[(d.swing==1)&(d.bunt!=1)|d.events.notna()]
def go(n,ps):
    with Pool(3) as P: d=pd.concat(P.map(one,ps),ignore_index=True)
    s=d[(d.swing==1)&(d.bunt!=1)].copy(); s['g']=pd.factorize(s.game_pk)[0]%2; t=s[s.whiff!=1]; k=t.groupby('u').size(); k=k.index[k>=400]; r=[t[t.u.isin(k)].groupby(['u','g']).foul.mean().unstack(),t[t.u.isin(k)&(t.strikes==2)].groupby(['u','g']).foul.mean().unstack(),s[s.u.isin(k)].groupby(['u','g']).whiff.mean().unstack()]; cv=lambda a,b:(np.cov(a[0],b[1])[0,1]+np.cov(a[1],b[0])[0,1])/2; j=r[0].dropna().index.intersection(r[1].dropna().index); r=[x.loc[j] for x in r]; sd=[cv(x,x)**.5 for x in r]; print('%-4s %d hitters: fouls a ball touched true sd %.2f, with two strikes %.2f; tie to misses %.2f'%(n,len(j),100*sd[0],100*sd[1],cv(r[0],r[2])/sd[0]/sd[2]))
for a in sys.argv[1:]: n,x=a.split('='); go(n,[p for v in x.split(',') for p in sorted(glob.glob(v+'/pitches-202[4-9]*'))])
