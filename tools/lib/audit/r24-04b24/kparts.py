# The best fifth's strikeouts, one part at a time changed to MLB's (count by count, plate appearances by arithmetic).   python3 -I kparts.py ARM=DIR,DIR
import sys,glob,numpy as np,pandas as pd; from multiprocessing import Pool
U='batter balls strikes description events swing whiff foul inplay bunt'.split()
def one(ps):
    d=pd.concat([pd.read_csv(p,sep='\t',usecols=U,low_memory=False) for p in ps]); 
    for c in U:
        if c not in('description','events'): d[c]=pd.to_numeric(d[c],errors='coerce')
    d=d[(d.bunt!=1)&(d.strikes<3)&(d.balls<4)]; e=d.events.fillna(''); t=pd.DataFrame(dict(PA=(e!='').groupby(d.batter).sum(),m=d[d.swing==1].groupby('batter').whiff.mean())); t=t[t.PA>=350]; b=t.index[t.m<=t.m.quantile(.2)]; d=d[d.batter.isin(b)]; o=np.zeros((4,3,5))
    for (i,j),a in d.groupby(['balls','strikes']): s=a.swing==1; n=s.sum(); h=a.description.eq('hit_by_pitch').sum(); o[int(i),int(j)]=[n/len(a),a[s].whiff.mean(),a[s].inplay.sum()/(n-a[s].whiff.sum()),a[~s].description.eq('called_strike').mean(),h/max(1,(~s).sum())]
    return o
def K(p):
    f=np.zeros((5,4)); 
    r={}
    for b in (3,2,1,0):
        for s in (2,1,0):
            w,m,ip,cs,h=p[b,s]; S=w*m; F=w*(1-m)*(1-ip); C=(1-w)*(1-h)*cs; B=(1-w)*(1-h)*(1-cs); up=1 if s==2 else r[(b,s+1)]; ball=0 if b==3 else r[(b+1,s)]
            r[(b,s)]=(S*up+C*up+B*ball+(0 if s==2 else F*up))/(1-(F if s==2 else 0))
    return 100*r[(0,0)]
if __name__=='__main__':
    J=[sorted(glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)) for y in (2024,2025,2026)]; n,_,v=sys.argv[1].partition('='); J+=[glob.glob(x+'/pitches-*') for x in v.split(',')]
    with Pool(4) as p: R=p.map(one,J,chunksize=1)
    M=np.mean(R[:3],0); O=np.mean(R[3:],0); print('the fifth that misses least, strikeouts %%: MLB %.2f, %s %.2f'%(K(M),n,K(O)))
    for l,i in (('swings and takes (swing, called strike)',[0,3,4]),('misses a swing',[1]),('in play or foul once touched',[2]),('misses and in play',[1,2])): x=O.copy(); x[:,:,i]=M[:,:,i]; print('  with MLB\'s %-42s %.2f'%(l,K(x)))
    x=O.copy(); x[:,2,0]=M[:,2,0]; x[:,2,3]=M[:,2,3]; print('  with MLB\'s swings and takes at two strikes only %.2f'%K(x))
