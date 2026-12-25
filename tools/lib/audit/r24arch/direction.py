# Which way the ball goes, and why, in MLB and in ours (state.md 505a): python3 -I direction.py SEASONDIR ..   directions: + is the pull side, degrees, where the ball was fielded or landed
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
W='stand inplay bunt launch_speed launch_angle hc_x hc_y spray plate_x plate_z release_speed pitch_type bat_speed attack_angle attack_direction intercept_ball_minus_batter_pos_y_inches batter'.split()
def load(p):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda c:c in W,low_memory=False) for f in sorted(glob.glob(p))],ignore_index=True)
    for c in W:
        if c in d and c not in('stand','pitch_type'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d=d[(d.inplay==1)&(d.bunt!=1)&d.launch_speed.notna()&d.launch_angle.notna()].copy()
    d['dir']=pd.to_numeric(d.spray,errors='coerce') if 'spray' in d else np.degrees(np.arctan2(d.hc_x-125.42,198.27-d.hc_y))
    s=np.where(d.stand=='R',-1,1); d['pull']=s*d['dir']; d['inn']=-d.plate_x*np.where(d.stand=='R',1,-1)   # inn: feet toward the batter
    if 'attack_direction' in d: d['ad']=pd.to_numeric(d.attack_direction,errors='coerce')*s; d['depth']=pd.to_numeric(d.intercept_ball_minus_batter_pos_y_inches,errors='coerce')
    return d[d.pull.abs()<60]
def tab(L,names,key,bins,pick=None):
    print('\n'+key+': mean pull direction, spread, % pulled 15+, % pushed 15+'); 
    for lo,hi in bins:
        r=[]
        for d in L:
            m=(d[key]>=lo)&(d[key]<hi); m&=pick(d) if pick else True; x=d.pull[m]; r.append('%6.1f %5.1f %5.1f %5.1f (%5d)'%(x.mean(),x.std(),100*(x>15).mean(),100*(x<-15).mean(),len(x)))
        print('  %6s to %-6s'%(lo,hi),'  | '.join(r))
if __name__=='__main__':
    with Pool(4) as p: D=p.map(load,['/root/b3-audit/ruled/pitches-2025-*','/root/b3-audit/ruled/pitches-2026-*']+[a+'/pitches-*' for a in sys.argv[1:]])
    M=pd.concat(D[:2]); O=pd.concat(D[2:]) if D[2:] else M[:0]; L=[M,O]; print('MLB 2025-26 | ours')
    g=lambda d:d.launch_angle<10; l=lambda d:(d.launch_angle>=10)&(d.launch_angle<25); f=lambda d:(d.launch_angle>=25)&(d.launch_angle<50); ev=[(0,75),(75,90),(90,100),(100,120)]
    tab(L,0,'launch_angle',[(-90,-40),(-40,-20),(-20,-5),(-5,5),(5,10),(10,18),(18,25),(25,32),(32,40),(40,50),(50,91)])
    for n,k in (('GROUNDERS',g),('LINERS',l),('FLIES',f)): print('\n'+n,end=''); tab(L,0,'launch_speed',ev,k); tab(L,0,'inn',[(-1.5,-.6),(-.6,-.2),(-.2,.2),(.2,.6),(.6,1.5)],k); tab(L,0,'release_speed',[(70,80),(80,86),(86,92),(92,96),(96,103)],k)
    d=M.dropna(subset=['ad','depth']); X=np.c_[np.ones(len(d)),d.ad,d.launch_angle.clip(-40,60),d.ad*d.launch_angle.clip(-40,60)/30]
    b,*_=np.linalg.lstsq(X,d.pull,rcond=None); r=d.pull-X@b; print('\nMLB: pull = %.1f %+.2f x bat direction %+.3f x launch %+.2f x both; explains %.0f %%, left %.1f degrees; n %d'%(*b,100*(1-r.var()/d.pull.var()),r.std(),len(d)))
    for lo,hi in ((-90,-20),(-20,0),(0,10),(10,25),(25,35),(35,50),(50,91)):
        q=d[(d.launch_angle>=lo)&(d.launch_angle<hi)]; c=np.polyfit(q.ad,q.pull,1); print('  launch %d to %d: pull = %.1f + %.2f x bat direction, left %.1f; bat direction mean %.1f spread %.1f; with depth r %.2f'%(lo,hi,c[1],c[0],(q.pull-np.polyval(c,q.ad)).std(),q.ad.mean(),q.ad.std(),np.corrcoef(q.ad,q.depth)[0,1]))
