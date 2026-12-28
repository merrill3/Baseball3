# 7b2g1j part 2: outside answer 10's one check. High inside sinkers (over 2.75 ft, over .25 ft inside), direction at the SAME place, by how the ball was hit; then by arm angle and release width.   python3 -W ignore tiers.py m8
import os; os.chdir('../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); from door import *
Q=[.1,.5,.9]; q=setup(json.load(open('out/door-%s.json'%sys.argv[1]))); rng=np.random.default_rng(10); PN=['RvR','RvL','LvL','LvR']; AR=pd.read_pickle('/root/w/arm.pkl')[['game_pk','at_bat_number','pitch_number','arm_angle','release_pos_z']].drop_duplicates(['game_pk','at_bat_number','pitch_number'])
def sq(ev,bat,v): return ev/(1.23*bat+.2116*v)   # Savant's squared up: exit speed over the most this bat and ball could give; .80 and up
for Y in ((2024,2025),(2026,)):
    d=swings(None,Y); d=d[(d.bat_speed>=50)&(d.k<2)&(d.z>2.5)&(d.ins>0)].reset_index(drop=True).merge(AR,on=['game_pk','at_bat_number','pitch_number'],how='left'); d['same']=d.same.astype(bool); write(d); ES=[told(d,run({**q,'seed':s},'ti'+os.path.basename(W))) for s in range(1,9)]; NE=len(ES)
    B=lambda f,v,ins,z,k:np.column_stack([np.ones(len(f)),f-28.8,(f-28.8)**2/10,(f-28.8)*ins,(f-28.8)*(z-2.4),(f-28.8)*(v-88)/10,ins,ins*ins,z,(v-88)/10,k,(f-28.8)*k])
    ii,zz,kk=d.ins.values,d.z.values,d.k.values.astype(float); X=[];y=[]
    for e in ES: g=(e.c>0).values&e.ad.notna().values; X.append(B(e.front.values,d.v.values,ii,zz,kk)[g]); y.append(e.ad.values[g])
    w=np.linalg.lstsq(np.vstack(X),np.concatenate(y),rcond=None)[0]; print('##',Y,'ours at a given place: scatter about our own line %.2f'%(np.concatenate(y)-np.vstack(X)@w).std())
    d['rm']=np.where(d.c>0,d.ad-B(d.front.values,d.v.values,ii,zz,kk)@w,np.nan); d['tm']=np.where(d.c==0,-1,np.where(d.c==1,0,np.where(sq(d.launch_speed,d.bat_speed,d.v)>=.8,2,1))); d.loc[(d.c==2)&d.launch_speed.isna(),'tm']=-1
    RO,TO,FO=[],[],[]
    for e in ES: RO.append(np.where(e.c>0,e.ad-B(e.front.values,d.v.values,ii,zz,kk)@w,np.nan)); TO.append(np.where(e.c==0,-1,np.where(e.c==1,0,np.where(sq(e.ev,e.bat,d.v)>=.8,2,1)))); FO.append(e.front.values)
    RO,TO,FO=map(np.array,(RO,TO,FO)); fm=d.front.values; tm=d.tm.values; rm=d.rm.values; pr=((~d.R)*2+(~d.same)*1).values; box=(d.z>2.75).values&(d.ins>.25).values; SI=(d.k==1).values
    print('  squared up, of 100 fair balls in the box: MLB %.0f, ours %.0f | exit speed there 10 50 90 MLB %s, ours %s'%(100*(tm[box&SI&(tm>0)]==2).mean(),100*np.mean([(t[box&SI&(t>0)]==2).mean() for t in TO]),T(d.launch_speed[box&SI&(tm>0)].quantile(Q).values,'%.0f'),T(np.mean([e.ev[box&SI&(e.c.values==2)].quantile(Q).values for e in ES],0),'%.0f')))
    def val(j,t,lo,hi,out=Q):   # ours less MLB of the direction with the place (and side, height, speed) taken out
        a=rm[j][np.isin(tm[j],t)&(fm[j]>=lo)&(fm[j]<hi)]; o=np.concatenate([r[j][np.isin(u[j],t)&(f[j]>=lo)&(f[j]<hi)] for r,u,f in zip(RO,TO,FO)]); return (np.quantile(o,out)-np.quantile(a,out)) if len(a)>5 and len(o)>5 else np.full(len(out),np.nan)
    def err(j,*a):
        r=[]
        for key in ('pitcher','batter'): c=pd.factorize(d[key].values[j])[0]; G=np.split(j[np.argsort(c,kind='stable')],np.cumsum(np.bincount(c))[:-1]); r.append(np.nanstd([val(np.concatenate([G[t] for t in rng.integers(0,len(G),len(G))]),*a) for _ in range(80)],0))
        return np.hypot(*r)
    TI=(('all touched',(0,1,2)),('fouls',(0,)),('fair',(1,2)),('fair, not squared up',(1,)),('fair, squared up',(2,)))
    def line(l,j,t,lo,hi): n=(np.isin(tm[j],t)&(fm[j]>=lo)&(fm[j]<hi)).sum(); print('    %-46s n %5d | %s (%s)'%(l,n,T(val(j,t,lo,hi),'%+.1f'),T(err(j,t,lo,hi),'%.1f')) if n>=60 else '    %-46s n %5d | too few'%(l,n))
    for k,kn in ((1,'sinkers'),(0,'four-seamers')):
        for p in range(4):
            j=np.flatnonzero(box&(d.k==k).values&(pr==p)); print('  %s %s'%(kn,PN[p]))
            for lo,hi in ((0,20),(20,25),(25,60)):
                for l,t in TI: 
                    if k==1 or l in('all touched','fouls','fair, squared up'): line('met %d to %d in, %s'%(lo,hi,l),j,t,lo,hi)
    wd=d.release_pos_x.abs().values; ar=d.arm_angle.values; S=np.flatnonzero(box&SI&~np.isnan(ar)); LP=(d.R!=d.same).values
    print('  arm angle 10 50 90 %s | width %s | their tie, pitchers\' balls: LHP r %.2f, RHP r %.2f'%(T(np.quantile(ar[S],Q),'%.0f'),T(np.quantile(wd[S],Q),'%.1f'),np.corrcoef(ar[S][LP[S]],wd[S][LP[S]])[0,1],np.corrcoef(ar[S][~LP[S]],wd[S][~LP[S]])[0,1]))
    ALL=(0,1,2)
    for l,g in (('left-handers',LP[S]),('right-handers',~LP[S])):
        for a0,a1,an in ((-90,25,'arm under 25'),(25,40,'arm 25 to 40'),(40,99,'arm over 40')):
            for w0,w1,wn in ((0,1.8,'under 1.8 ft'),(1.8,2.6,'1.8 to 2.6'),(2.6,9,'over 2.6')): line('%s, %s, %s, met under 25'%(l,an,wn),S[g&(ar[S]>=a0)&(ar[S]<a1)&(wd[S]>=w0)&(wd[S]<w1)],ALL,0,25)
    print('  both at once: the residual (ours less MLB, degrees, balls met under 25 in) by 10 degrees lower arm and by 1 ft wider; errors by pitchers, by hitters')
    def reg(j):
        j=j[(tm[j]>=0)&(fm[j]<25)]; x=np.column_stack([-(ar[j]-35)/10,wd[j]-2]+[pr[j]==p for p in np.unique(pr[j])]).astype(float); y=-rm[j]; I=np.linalg.pinv(x.T@x); b=I@(x.T@y); e=y-x@b; o=[]
        for key in ('pitcher','batter'): c=pd.factorize(d[key].values[j])[0]; U=np.zeros((c.max()+1,x.shape[1])); np.add.at(U,c,x*e[:,None]); o.append(np.sqrt(np.diag(I@(U.T@U)@I))[:2])
        return len(j),b[:2],o
    for l,g in [('all four pairs',np.ones(len(S),bool))]+[(PN[p],pr[S]==p) for p in range(4)]: n,b,o=reg(S[g]); print('    %-15s n %5d | arm %+.2f (%.2f, %.2f) | width %+.2f (%.2f, %.2f)'%(l,n,b[0],o[0][0],o[1][0],b[1],o[0][1],o[1][1]))
