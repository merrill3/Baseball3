# Every pitch type across its whole spread, ours beside MLB's (the owner, Dec 25, 2026; state.md 505b): python3 -I bypitch.py [--all] SEASONDIR ..
# Per pitch (5th, 20th, 40th, 50th, 60th, 80th, 95th): speed, rise, side movement (+ arm side), where it lands (+ away from the batter; height), exit speed, launch. Per pitcher-season (100+ of the type; wOBA by the same value per result on both sides): use, zone, swings off it, misses, wOBA on contact and at the plate, with chance taken out the same way on both sides (same pitch counts are drawn).
# x: the gap over the allowance: 2.5 of the change between MLB's own seasons, never under a floor nobody would feel (FLOOR).
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
W='pitcher batter stand p_throws pitch_type release_speed ivb hb pfx_x pfx_z plate_x plate_z launch_speed launch_angle swing whiff inplay bunt events woba_value woba_denom zone count sz_top sz_bot'.split(); T='FF SI FC SL ST CU CH FS'.split(); Q=[5,20,40,50,60,80,95]
FLOOR={'speed':.5,'rise':.7,'side':.7,'across':.08,'height':.08,'exit':1.,'launch':1.5,'use':2.,'zone':1.5,'chase':1.5,'whiff':1.5,'wOBA':.012,'contact':.015}
def load(p):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda c:c in W,low_memory=False) for f in sorted(glob.glob(p))],ignore_index=True)
    for c in d.columns:
        if c not in('stand','p_throws','pitch_type','events','count'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d['pitch_type']=d.pitch_type.replace({'KC':'CU','CS':'CU'}); d=d[d.pitch_type.isin(T)]; h=np.where(d.p_throws=='R',1,-1)
    d['speed']=d.release_speed; d['rise']=d.ivb; hb=d.hb  # both sides: + is the pitcher's arm side; ours needs move.js
    d['side']=hb; d['across']=d.plate_x*np.where(d.stand=='R',1,-1); d['height']=d.plate_z; b=(d.inplay==1)&(d.bunt!=1); d['exit']=d.launch_speed.where(b); d['launch']=d.launch_angle.where(b)
    V={'single':.9,'double':1.25,'triple':1.6,'home_run':2.,'walk':.7,'hit_by_pitch':.7,'field_error':.9,'fielders_choice':.9,'catcher_interf':.7}; e=d.events; d['woba_value']=e.map(V).fillna(0.).astype(float); d['woba_denom']=(e.notna()&~e.isin(['','intent_walk','sac_bunt','sac_bunt_double_play','truncated_pa'])).astype(float)
    d['off']=(d.plate_x.abs()>.83)|(d.plate_z>3.5)|(d.plate_z<1.5); R={}
    rng=np.random.default_rng(3)
    for t in T:
        x=d[d.pitch_type==t]; r=rng.random(len(x))
        for m in('speed','rise','side','across','height','exit','launch'): v=x[m].dropna(); R[t,m]=np.r_[v.mean(),np.percentile(v,Q)] if len(v)>50 else np.full(8,np.nan)
        n=x.groupby('pitcher').agg(n=('speed','size'),zone=('off',lambda v:100*(1-v.mean())),sw=('swing','sum'),wh=('whiff','sum')); tot=d.groupby('pitcher').size(); n['use']=100*n.n/tot.reindex(n.index)
        o=x[x.off]; n['chase']=100*o.groupby('pitcher').swing.mean(); n['whiff']=100*n.wh/n.sw.clip(lower=1); y=x[x.woba_denom>0]; g=y.groupby('pitcher').agg(w=('woba_value','sum'),k=('woba_denom','sum')); n['wOBA']=g.w/g.k; n['pa']=g.k; z=y[(y.inplay==1)].groupby('pitcher').agg(w=('woba_value','sum'),k=('woba_denom','sum')); n['contact']=z.w/z.k; n['bip']=z.k
        ok=n[n.n>=100]; k={'zone':ok,'chase':ok,'use':n[(n.n>=20)&(tot.reindex(n.index)>=300)],'whiff':ok[ok.sw>=60],'wOBA':ok[ok.pa>=50],'contact':ok[ok.bip>=40]}
        L={'zone':100*(1-x.off.mean()),'chase':100*o.swing.mean(),'use':100*len(x)/len(d),'whiff':100*x.whiff.sum()/x.swing.sum(),'wOBA':y.woba_value.sum()/y.woba_denom.sum(),'contact':z.w.sum()/z.k.sum()}
        for m,q in k.items(): R[t,m]=np.r_[L[m],np.percentile(q[m].dropna(),Q)] if len(q)>15 else np.r_[L[m],np.full(7,np.nan)]
    return R
if __name__=='__main__':
    P=['/root/b3-audit/ruled/pitches-%d-*'%y for y in(2024,2025,2026)]+[a+'/pitches-*' for a in sys.argv[1:] if a[0]!='-']
    with Pool(4) as p: A=p.map(load,P)
    M,O=A[:3],A[3:]; out=0; n=0; far=[]; N=['mean']+['%dth'%q for q in Q]; S={}
    for m in FLOOR:
        print('\n'+m+('  (each pitch)' if m in('speed','rise','side','across','height','exit','launch') else '  (pitchers)')); print('     '+''.join('%18s'%q for q in N))
        for t in T:
            a=np.array([r[t,m] for r in M]); b=np.array([r[t,m] for r in O]); mu,ou=a.mean(0),b.mean(0); al=np.maximum(2.5*np.sqrt(a.var(0,ddof=1)*(1/3+1/len(b))),FLOOR[m]); x=(ou-mu)/al; k=np.isfinite(x); n+=k.sum(); out+=(abs(x[k])>1).sum(); S[m,t]=x
            print('  '+t+' '+''.join(('%7.3g %7.3g%s ' if m!='wOBA' and m!='contact' else '%7.3f %7.3f%s ')%(p,q,'**' if abs(z)>2 else '* ' if abs(z)>1 else '  ') for p,q,z in zip(mu,ou,x)))
            far+=[(abs(z),z,m,t,q,p,o) for z,q,p,o in zip(x,N,mu,ou) if np.isfinite(z)]
    assert not any(np.isnan(r[t,m][0]) for r in O for t in T for m in FLOOR),'a column is blank: play the season with move.js'
    print('\n(MLB, ours; * past the allowance, ** past twice it)\n\nplaces past the allowance, of 8:   '+' '.join('%4s'%t for t in T))
    for m in FLOOR: print('  %-10s                       '%m+' '.join('%4d'%np.sum(abs(S[m,t])>1) for t in T))
    print('out %d of %d; past twice %d\nfarthest:'%(out,n,sum(f[0]>2 for f in far)))
    for f in sorted(far,reverse=True)[:30]: print('  %-8s %s %-5s MLB %8.3f ours %8.3f  x %+.1f'%(f[2],f[3],f[4],f[5],f[6],f[1]))
