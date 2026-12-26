# Why the hitters who miss least still strike out too often: each fifth's plate appearances by step.   python3 -I bestfifth.py mlb NAME=DIR,DIR
import sys,glob,numpy as np,pandas as pd; from multiprocessing import Pool
U='batter balls strikes description events swing whiff foul inplay bunt plate_x plate_z bat_speed game_pk at_bat_number'.split()
def one(ps):
    d=pd.concat([pd.read_csv(p,sep='\t',usecols=U,low_memory=False) for p in ps]); 
    for c in U:
        if c not in('description','events'): d[c]=pd.to_numeric(d[c],errors='coerce')
    d=d[d.bunt!=1]; e=d.events.fillna(''); d['PA']=e!=''; d['K']=e.str.startswith('strikeout'); d['KL']=d.K&(d.description=='called_strike'); d['two']=d.strikes==2; d['cs']=d.description.eq('called_strike'); d['z']=(d.plate_x.abs()<=.83)&d.plate_z.between(1.6,3.4)
    sw=d[d.swing==1]; g=d.groupby('batter'); t=pd.DataFrame(dict(PA=g.PA.sum(),m=sw.groupby('batter').whiff.mean())); t=t[t.PA>=350]; t['q']=pd.qcut(t.m,5,labels=False); d['q']=d.batter.map(t.q); d=d[d.q.notna()]; o=[]
    for q in range(5):
        a=d[d.q==q]; s=a[a.swing==1]; s2=s[s.two]; s1=s[~s.two]; t2=a[a.two&(a.swing!=1)]; p=a.PA.sum(); o.append([100*a.K.sum()/p,100*a.KL.sum()/p,100*(a.K&~a.KL).sum()/p,100*a.groupby(['game_pk','at_bat_number']).two.any().mean(),len(a)/p,100*s.whiff.mean(),100*s1.whiff.mean(),100*s2.whiff.mean(),100*s1.foul.mean(),100*s2.foul.mean(),100*s1.inplay.mean(),100*s2.inplay.mean(),100*(a[~a.two].swing==1).mean(),100*(a[a.two].swing==1).mean(),100*a[~a.two].cs.mean(),100*a[a.two].cs.mean(),100*a[a.z].swing.mean(),100*a[~a.z].swing.mean(),a.bat_speed[a.swing==1].mean()])
    return np.array(o)
if __name__=='__main__':
    J=[]
    for a in sys.argv[1:]:
        if a=='mlb': J+=[('MLB',sorted(glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y))) for y in (2024,2025,2026)]
        else: n,_,v=a.partition('='); J+=[(n,glob.glob(x+'/pitches-*')) for x in v.split(',')]
    with Pool(4) as p: R=p.map(one,[j[1] for j in J],chunksize=1)
    N=['strikeouts %','  looking','  swinging','reach two strikes %','pitches a PA','misses, all','misses, under 2','misses, 2 strikes','fouls, under 2','fouls, 2 strikes','in play, under 2','in play, 2 strikes','swings, under 2','swings, 2 strikes','called, under 2','called, 2 strikes','swings in zone','swings off it','bat speed']
    n=list(dict.fromkeys(j[0] for j in J)); A={k:np.mean([r for j,r in zip(J,R) if j[0]==k],0) for k in n}; print('%-22s'%'fifths, least misses first',' | '.join('%-34s'%k for k in n))
    for i,l in enumerate(N): print('%-26s'%l,' | '.join(' '.join('%6.2f'%x for x in A[k][:,i]) for k in n))
