# 7b2q4: MLB's rows and ours in one shape: a row a play; h the man asked about (3: on third; 2: on second), r what became of him (held, up, out: at the next base, oth: put out another way), d what the defense got.
import pandas as pd,numpy as np
OUTP=['Parc du Vieux-Port','Arroyo Field'] # Montreal, and New Mexico at 5,310 ft (Denver's place in our league)
def shape(d):
    d=d.copy()
    for k in (1,2,3): d['e%d'%k]=pd.to_numeric(d['e%d'%k],errors='coerce'); d['a%d'%k]=pd.to_numeric(d['a%d'%k],errors='coerce')
    for k in (2,3):
        e,a=d['e%d'%k],d['a%d'%k]; r=np.where(e.isna()|(e==k),'held',np.where(e>k,'up',np.where(a==k+1,'out','oth'))); d['r%d'%k]=np.where((d.occ.values>>(k-1))&1,r,'')
    b0=d.batout; hit=d[['r2','r3']].isin(['out','oth']).any(axis=1); on1=(d.e1==0); n=b0*1+hit*1+on1*1
    ov=(d.outs+n>=3)  # the inning ended on others: his run doesn't count and the words don't name him
    for k in (2,3): c='r%d'%k; d[c]=np.where(ov&d[c].isin(['held','up']),'over',d[c])
    d['d']=np.where(hit&(b0|on1),'both',np.where(hit,'him',np.where(b0,'first',np.where(on1,'second',np.where(d.err,'error','none'))))); d['st']=d.occ.map({2:'2',4:'3',5:'13',6:'23'}); d['side']=np.where(d.dir>0,'behind','front'); return d.reset_index(drop=True)
def nobunt(q):
    b=pd.read_pickle('/root/w/bunt639.pkl'); b=b[b.bu==True]; return q[~pd.MultiIndex.from_frame(q[['game_pk','at_bat_number']]).isin(pd.MultiIndex.from_frame(b[['game_pk','at_bat_number']]))]  # the words don't say a fielder's choice was bunted (bunts.py)
def mlb():
    q=nobunt(pd.read_pickle('/root/w/m639.pkl')); q=q[~q.bunt&~q.air&(q.home_team!='COL')&(q.events!='catcher_interf')].rename(columns=dict(outs_when_up='outs',hit_location='pos',launch_speed='ev',launch_angle='la'))
    q['batout']=q.events.isin(['field_out','grounded_into_double_play'])|((q.events=='double_play')&~(q.eB>0)); return shape(q)
def ours(a='hbfw'):
    d=pd.read_pickle('/root/w/o639-%s.pkl'%a); d=d[~d.park.isin(OUTP)]; d['batout']=d.eB==0; return shape(d)
GM={k:v*29/30/2 for k,v in pd.read_pickle('/root/w/g639.pkl').items()}
def pct(x,c,v): return 100*(x[c]==v).mean() if len(x) else float('nan')
def err(x,f,y='y'):
    """binomial error beside the years' own; the larger"""
    p=f(x)/100; n=len(x); b=100*(p*(1-p)/max(n,1))**.5; v=[f(g) for _,g in x.groupby(y)]; s=np.std(v,ddof=1)/len(v)**.5 if len(v)>1 else 0; return max(b,s)
