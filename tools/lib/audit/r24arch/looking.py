# Where strikeouts looking fall short of MLB's: with two strikes, the places thrown, the takes and the umpire's calls, each switched to MLB's (state.md 505a).
# python3 -I looking.py SEASONDIR ..   MLB from /root/b3-audit/ruled, 2025 (our umpire's year) and 2024-25
import pandas as pd,numpy as np,glob,sys,itertools; from multiprocessing import Pool
W='sz_top sz_bot plate_x plate_z stand strikes description swing events game_pk at_bat_number bunt type'.split()
NORM='--norm' in sys.argv   # heights on each batter's own zone (1.6 to 3.4 ft)
def load(p):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda c:c in W,low_memory=False) for f in sorted(glob.glob(p))],ignore_index=True)
    ev=d.events.fillna('').astype(str); pa=((ev!='')&~ev.isin(['truncated_pa','intent_walk'])).sum(); t=d[(d.strikes==2)&d.plate_x.notna()].copy()
    t['x']=np.where(t.stand=='L',-1,1)*t.plate_x; t['i']=np.clip(np.floor((t.x+2)/.2),0,19).astype(int); t['zn']=1.6+1.8*(t.plate_z-t.sz_bot)/(t.sz_top-t.sz_bot) if NORM else t.plate_z; t=t[t.zn.notna()].copy(); t['j']=np.clip(np.floor(t.zn/.2),0,19).astype(int); g=np.zeros((3,20,20))
    sw=(t.swing==1).values; cs=t.description.astype(str).str.contains('called_strike').values
    np.add.at(g[0],(t.i.values,t.j.values),1); np.add.at(g[1],(t.i.values,t.j.values),~sw); np.add.at(g[2],(t.i.values,t.j.values),cs&~sw)
    e=t.events.fillna('').astype(str); return g,pa,dict(reach=100*t.groupby(['game_pk','at_bat_number']).ngroups/pa,pitches=len(t)/pa*100,look=100*(cs&~sw).sum()/pa,k=100*ev.str.startswith('strikeout').sum()/pa,takes=100*(~sw).mean())
if __name__=='__main__':
    P=['/root/b3-audit/ruled/pitches-2024-*','/root/b3-audit/ruled/pitches-2025-*','/root/b3-audit/ruled/pitches-2026-*']+[a+'/pitches-*' for a in sys.argv[1:] if a[0]!='-']
    with Pool(4) as p: R=p.map(load,P)
    def add(L): return sum(r[0] for r in L),sum(r[1] for r in L)
    for n,r in zip(P,R): print(n[-32:],{k:round(v,2) for k,v in r[2].items()})
    og,on=add(R[3:])
    for nm,L in (('2025',R[1:2]),('2024-25',R[:2]),('2026',R[2:3])):
        mg,mn=add(L); f=lambda g,n:(100*g[0].sum()/n,g[0]/g[0].sum(),g[1]/np.maximum(g[0],1),g[2]/np.maximum(g[1],1)); O,M=f(og,on),f(mg,mn); fill=lambda a,b,w:np.where(w>=5,a,b)
        O=(O[0],O[1],fill(O[2],M[2],og[0]),fill(O[3],M[3],og[1])); M=(M[0],M[1],fill(M[2],O[2],mg[0]),fill(M[3],O[3],mg[1])); v=lambda s:(lambda a:a[0]*(a[1]*a[2]*a[3]).sum())([M[i] if s[i] else O[i] for i in range(4)]); tot=np.zeros(4); pr=list(itertools.permutations(range(4)))
        for q in pr:
            s=[0]*4; b=v(s)
            for i in q: s[i]=1; c=v(s); tot[i]+=c-b; b=c
        print(nm,'ours %.2f MLB %.2f | '%(v([0]*4),v([1]*4)),'pitches with two strikes %+.2f, places %+.2f, takes %+.2f, calls %+.2f'%tuple(tot/len(pr)))
        w=(O[0]*O[1]*O[2]+M[0]*M[1]*M[2])/2*(M[3]-O[3]); xs=np.arange(20)*.2-1.9; zs=np.arange(20)*.2+.1; X,Z=np.meshgrid(xs,zs,indexing='ij'); mid=(Z>1.6)&(Z<3.4)
        reg={'above':Z>3.4,'below':Z<1.6,'first-base side of a righty (outside)':mid&(X>.8),'inside':mid&(X<-.8),'in the zone':mid&(abs(X)<.8)}
        for n,m in reg.items(): ot=(og[1]*m).sum(); mt=(mg[1]*m).sum(); print('   calls worth %+.2f %s; called a 100 takes there: ours %.1f MLB %.1f; takes there a 100 batters: ours %.2f MLB %.2f'%(w[m].sum(),n,100*(og[2]*m).sum()/ot,100*(mg[2]*m).sum()/mt,100*ot/on,100*mt/mn))
        z=np.zeros((20,20),bool); z[6:14,6:14]=True; zo=lambda g:(100*g[0][z].sum()/g[0].sum(),100*g[1][z].sum()/g[0][z].sum(),100*g[1][~z].sum()/g[0][~z].sum()); print('   in the middle box %, taken in it %, taken out of it %: ours',np.round(zo(og),2),'MLB',np.round(zo(mg),2))
