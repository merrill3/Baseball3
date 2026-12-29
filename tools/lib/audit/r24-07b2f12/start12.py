# 7b2f12 (666), part 1: how MLB's infielders spread around their usual spot, from the starts on each listed play; ours (meas2, like2) read the same way on the same 15 ft squares. Counts only.   python3 -I -W ignore start12.py
import sys; sys.path.insert(0,'../r24-07b2f9b'); sys.argv=['x']; from lib651 import *
SEEDS=(631,632,633,634); NM={3:'first',4:'second',5:'third',6:'short'}; ST=('nobody on','man on first'); SQ=15**2/12
m=mlb(False); m=m[(m.pos>=3)&m.bases.isin([0,1])].copy(); m['st']=(m.bases==1)*1; m['L']=(m.stand=='L')*1; m['low']=m.launch_angle<10
t=pd.concat([pd.read_csv(f,usecols=['game_pk','home_team','away_team'],encoding='utf-8-sig').drop_duplicates() for f in glob.glob('/root/w/bip/bip-*.csv')]).drop_duplicates('game_pk').set_index('game_pk'); m['club']=np.where(m.inning_topbot=='Top',m.home_team,t.away_team.reindex(m.game_pk).values); m['cy']=m.club.astype(str)+m.y.astype(str); m['x'],m['y0']=m.stx,m.sty
def ourmen(arm):   # one row a man a low ball: his start; had: he had it, or was nearest the line of one that got through
    o,_,d=ours(arm,SEEDS); o=o[~(o.who<2)].copy() if False else o; at=d[:,17]; at=np.where(at<-90,dg(o.x,o.y),at); S=np.stack([np.c_[o['x%d'%p],o['y%d'%p]] for p in (3,4,5,6)],1); c=np.where(o.inf,o.who-2,abs(aside(S,at)).argmin(1)); L=[]
    for i,p in enumerate((3,4,5,6)): L.append(pd.DataFrame(dict(pos=p,L=o.L.astype(int),st=(o.bases==1)*1,x=S[:,i,0],y0=S[:,i,1],had=(c==i)&(o.who>=2).values,b=o.bases)))
    z=pd.concat(L); return z[z.b.isin([0,1])].reset_index(drop=True)
def off(z,by,sq,seed=1):   # feet across (+ right) and deep from the mean of the group; on squares: centres for the sd, drawn places for the 10 50 90
    if sq=='ours': x,y=GX(z.x),GY(z.y0)
    else: x,y=z.x.values,z.y0.values
    z=z.assign(x_=x,y_=y); g=z.groupby(by)[['x_','y_']].transform('mean'); n=z.groupby(by).x_.transform('size').values; r0=np.hypot(g.x_,g.y_); a0=np.arctan2(g.x_,g.y_); f=lambda x,y:(np.hypot(x,y)*np.sin(np.arctan2(x,y)-a0),np.hypot(x,y)*np.cos(np.arctan2(x,y)-a0)-r0); r=np.random.default_rng(seed); u=(lambda:r.uniform(-7.5,7.5,len(z))) if sq else (lambda:0); a,b=f(x,y); c,e=f(x+u(),y+u()); return a.values,b.values,c.values,e.values,n
def line(v,w,n,sq,adj=True):   # true sd: the square's own width off, and the group's own mean paid for
    k=np.maximum(n/np.maximum(n-1,1),1) if adj else 1; s2=(v*v*k)[n>4].mean(); s=np.sqrt(max(s2-(SQ if sq else 0),0)); return s,np.quantile(w[n>4],[.1,.5,.9])
A={a:ourmen(a) for a in ('meas2','like2')}; tot={a:np.zeros((4,2)) for a in A}
def se(z,v): g=pd.factorize(z.game_pk)[0]; x=v*v-(v*v).mean(); s=np.sqrt((np.bincount(g,x)**2).sum())/len(x); return s
print('feet around the spot for that side and state: true sd (the 15 ft squares\' own width off) across, deep; drawn 10th 50th 90th. MLB: low balls listed to him | ours meas2, like2: only the man who had it; [every man, sd]')
for st in (0,1):
    for L in (0,1):
        for p in (5,6,4,3):
            q=m[(m.pos==p)&(m.st==st)&(m.L==L)]; z=q[q.low]; by=['pos','st','L']; a,b,c,e,n=off(z,by,'mlb'); sa,qa=line(a,c,n,1); sb,qb=line(b,e,n,1); T='  %-12s v %s %-6s %6d MLB across %4.1f (%.1f) %4.0f %3.0f %3.0f deep %4.1f (%.1f) %4.0f %3.0f %3.0f'%(ST[st],'RL'[L],NM[p],len(z),sa,se(z,a)/(2*max(sa,1)),*qa,sb,se(z,b)/(2*max(sb,1)),*qb)
            for k,arm in enumerate(A):
                o=A[arm]; o=o[(o.pos==p)&(o.st==st)&(o.L==L)]; h=o[o.had]; a_,b_,c_,e_,n_=off(h,by,'ours'); u,qu=line(a_,c_,n_,1); v,qv=line(b_,e_,n_,1); a2,b2,_,_,n2=off(o,by,None); T+=' | %s %4.1f %4.0f %3.0f %3.0f; %4.1f %4.0f %3.0f %3.0f [%.1f %.1f]'%(arm,u,*qu,v,*qv,a2.std(),b2.std()); 
                if st==0: tot[arm][{5:0,6:1,4:2,3:3}[p]]+=[abs(u-sa)/2,abs(v-sb)/2]
            print(T)
print('mean miss of the sd, nobody on, across deep, third short second first:'); [print('  ',a,' '.join('%.1f %.1f;'%tuple(v) for v in tot[a]),'in all %.1f'%tot[a].mean()) for a in A]
print('MLB, nobody on, low balls: true sd across, deep: around the spot | the club\'s own (club, year) | the man\'s own (man, year); by year around the spot 2024 2025 2026; every launch around the spot')
for L in (0,1):
    for p in (5,6,4,3):
        z=m[(m.pos==p)&(m.st==0)&(m.L==L)]; w=z[z.low]; T=[]
        for by in (['pos'],['cy'],['fid','y']): a,b,c,e,n=off(w,by,'mlb'); T.append('%4.1f %4.1f (%4.0f %3.0f %3.0f; %4.0f %3.0f %3.0f)'%(line(a,c,n,1)[0],line(b,e,n,1)[0],*line(a,c,n,1)[1],*line(b,e,n,1)[1]))
        Y=[]
        for y in (2024,2025,2026): a,b,c,e,n=off(w[w.y==y],['pos'],'mlb'); Y.append('%.1f %.1f'%(line(a,c,n,1)[0],line(b,e,n,1)[0]))
        a,b,c,e,n=off(z,['pos'],'mlb'); print('  v %s %-6s '%('RL'[L],NM[p])+' | '.join(T)+' | '+'; '.join(Y)+' | %.1f %.1f'%(line(a,c,n,1)[0],line(b,e,n,1)[0]))
print('the mean spot, nobody on, feet from home and degrees: MLB; meas2; like2 (every man)')
for L in (0,1):
    for p in (5,6,4,3):
        g=lambda x,y:'%.1f %.1f'%(np.hypot(x.mean(),y.mean()),dg(x.mean(),y.mean())); z=m[(m.pos==p)&(m.st==0)&(m.L==L)&m.low]; print('  v %s %-6s '%('RL'[L],NM[p]),g(z.x,z.y0),'; '.join(['']+[g(o.x,o.y0) for o in [A[a][(A[a].pos==p)&(A[a].st==0)&(A[a].L==L)] for a in A]]))
