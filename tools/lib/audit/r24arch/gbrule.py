# MLB's own low contacts (fair and foul) through our direction rule (SWING.dir): is the rule's form or the bats that feed it at fault for grounders' flat shape? (state.md 520h)   python3 -I gbrule.py CACHE2.pkl
import pandas as pd,numpy as np,glob,sys,os; from multiprocessing import Pool
C='events stand type launch_speed launch_angle hc_x hc_y inplay foul bunt attack_direction attack_angle swing_path_tilt plate_x plate_z bat_speed release_speed home_team inning_topbot description intercept_ball_minus_batter_pos_y_inches'.split(); T='events stand type home_team inning_topbot description'.split()
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=C,low_memory=False)
    for c in C:
        if c not in T: d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    return d[((d.inplay==1)|(d.foul==1))&(d.bunt!=1)&(d.launch_angle<10)]
if __name__=='__main__':
    if not os.path.exists(sys.argv[1]):
        with Pool(4) as P: pd.concat(P.map(one,[p for y in (2025,2026) for p in glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)])).reset_index(drop=True).to_pickle(sys.argv[1])
    d=pd.read_pickle(sys.argv[1]); print('low contacts',len(d),'fair',int((d.inplay==1).sum()),'| descriptions:',d.description.dropna().sample(3,random_state=1).tolist())
    a=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y)); d['p']=np.where(d.stand=='R',-a,a); d['ad']=-d.attack_direction; d['u']=d.launch_angle-d.attack_angle; d['ins']=np.where(d.stand=='R',-d.plate_x,d.plate_x)
    q=d[d.ad.between(-45,45)&d.attack_angle.between(-30,50)&d.plate_z.notna()&d.ins.notna()&d.bat_speed.between(50,95)&d.release_speed.notna()&d.launch_speed.notna()].copy(); print('with bat readings',len(q))
    r=np.random.default_rng(1); u=q.u.clip(-70,70); kept=(1-q.launch_speed/(1.23*q.bat_speed+.23*.92*q.release_speed)).clip(0,.7); tilt=np.radians((33.2-7*(q.plate_z-2.25)).clip(15,45))
    def rule(bat=1.3,top=None,k=1.): 
        b=bat*q.ad
        if top: b=np.where(b>top[0],top[0]+(b-top[0])*top[1],b)
        return 15.5155-k*np.tan(tilt)*u+b+7.7*q.ins+r.normal(size=len(q))*np.sqrt(((2.7744+1.8923*u*u/1000)*(1+17.154*kept**2))**2+(np.radians(5.5)/np.cos(tilt)**2*u)**2)
    E=np.arange(-48,49,8); S=lambda v:np.histogram(v,E)[0]/len(v)*100; f=lambda v:' '.join('%5.1f'%x for x in v); M=S(q[(q.inplay==1)&q.p.abs().le(48)].p)
    print('pull side +; slices from -48 by 8'); print('%-40s'%'MLB, fair',f(M))
    q['o']=rule(); g=q[q.o.abs()<=45]; print('%-40s'%'our rule on MLB swings, fair by it',f(S(g.o)),'wrong %.1f; fair share %.3f (MLB %.3f)'%(abs(S(g.o)-M).sum()/2,len(g)/len(q),(q.inplay==1).mean()))
    k=q[(q.inplay==1)&(q.o.abs()<=45)]; print('%-40s'%'the same, only the balls MLB kept fair',f(S(k.o)),'wrong %.1f'%(abs(S(k.o)-M).sum()/2))
    print('by bat direction: share fair MLB, ours | mean (sd) of fair balls MLB, ours | past 40 % MLB, ours')
    for lo in range(-30,35,5):
        b=q.ad.between(lo,lo+5,inclusive='left'); m=q[b&(q.inplay==1)&q.p.abs().le(48)]; o=q[b&(q.o.abs()<=45)]; print('  %4d n %6d  %.2f %.2f | %6.1f (%4.1f) %6.1f (%4.1f) | %5.1f %5.1f'%(lo,b.sum(),(q[b].inplay==1).mean(),len(o)/b.sum(),m.p.mean(),m.p.std(),o.o.mean(),o.o.std(),100*(m.p>40).mean(),100*(o.o>40).mean()))
    t=d.description.fillna(''); w=d[(d.inplay==1)&d.p.abs().le(48)].copy(); w['f']=np.where(w.stand=='R',-w.p,w.p); v=w.groupby(['home_team','inning_topbot']).p.agg(peak=lambda x:100*x.between(16,32).mean(),line=lambda x:100*(x>40).mean(),n='size').unstack(); top=[c for c in v.peak.columns if str(c).lower().startswith('top')][0]
    for c in ('peak','line'): h=v[c]; n=v.n; print('parks,',c,'share: visitors only sd %.2f (luck %.2f), home hitters sd %.2f, the two together r %.2f'%(h[top].std(),np.sqrt((h[top]*(100-h[top])/n[top]).mean()),h.drop(columns=top).iloc[:,0].std(),np.corrcoef(h[top],h.drop(columns=top).iloc[:,0])[0,1]),'low, high',h[top].nsmallest(3).round(1).to_dict(),h[top].nlargest(3).round(1).to_dict())
