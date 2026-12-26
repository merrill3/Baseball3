# The slant of one pitcher's misses, MLB beside ours: axis, spreads, tails, arm slot, count, pitch pairs (for gemini/slanted-misses.md; 523 does it in full).   python3 -I slant.py CACHE.pkl DIR..
import pandas as pd,numpy as np,glob,sys,os; from multiprocessing import Pool
C='game_pk at_bat_number pitch_number pitcher batter stand p_throws balls strikes pitch_type plate_x plate_z arm_angle hb ivb release_pos_x release_pos_z'.split(); T=('stand','p_throws','pitch_type')
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False)
    for c in d:
        if c not in T: d[c]=pd.to_numeric(d[c],errors='coerce')
    d['y']=int(os.path.basename(p)[8:12]) if '/ruled/' in p else hash(os.path.dirname(p))%9999; d['t']=d.pitch_type.replace({'KC':'CU','CS':'CU'}); return d[d.plate_x.notna()&d.t.isin(['FF','SI','FC','SL','ST','CU','CH','FS'])]
def prep(D):
    D=D.reset_index(drop=True); s=np.where(D.p_throws=='R',-1.,1.); D['arm']=D.plate_x*s; D['hv']=D.hb*s if 'hb' in D else np.nan; D['s']=D.strikes.clip(upper=2); g=D.groupby(['y','pitcher','t','balls','strikes','stand']); n=g.arm.transform('size'); k=np.sqrt(n/(n-1).clip(lower=1)); D['a']=(D.arm-g.arm.transform('mean'))*k; D['v']=(D.plate_z-g.plate_z.transform('mean'))*k; D['n']=n; return D
def ax(q):
    c=np.cov(q.a,q.v); w,e=np.linalg.eigh(c); u=e[:,1]*np.sign(e[1,1] or 1); th=np.degrees(np.arctan2(u[1],u[0])); L=q.a*u[0]+q.v*u[1]; X=-q.a*u[1]+q.v*u[0]; return np.corrcoef(q.a,q.v)[0,1],q.a.std(),q.v.std(),th,np.sqrt(w[1]),np.sqrt(w[0]),(abs(L)>2*L.std()).mean()*100,(abs(L)>3*L.std()).mean()*100,(abs(X)>2*X.std()).mean()*100,(abs(X)>3*X.std()).mean()*100
if __name__=='__main__':
    c=sys.argv[1]
    with Pool(4) as P:
        M=pd.read_pickle(c) if os.path.exists(c) else prep(pd.concat(P.map(one,[p for y in (2024,2025,2026) for p in glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)]))); M.to_pickle(c) if not os.path.exists(c) else 0
        O=prep(pd.concat(P.map(one,[p for x in sys.argv[2:] for p in glob.glob(x+'/pitches-*')])))
    m,o=M[M.n>=15],O[O.n>=15]; ty=['FF','SI','FC','SL','ST','CU','CH','FS']; print('pitches',len(m),len(o)); print('type: tie, SD side, SD height, axis (90 = up and down, less: high toward the arm side), SD along, across, past 2 and 3 SD along, across')
    for t in ty:
        for n,D in (('MLB',m),('Sim',o)): print(t,n,'%.2f | %.2f %.2f | %3.0f | %.2f %.2f | %.1f %.1f | %.1f %.1f'%ax(D[D.t==t]),'' if n=='Sim' else '| tie by year '+' '.join('%.2f'%np.corrcoef(q.a,q.v)[0,1] for _,q in D[D.t==t].groupby('y')))
    print('MLB by arm angle: tie / axis / SD along / across; and share')
    for t in ('FF','SI','SL','CU','CH'):
        print(t,' '.join('%d-%d: %.2f %3.0f %.2f %.2f;'%((a,b)+tuple(np.array(ax(q))[[0,3,4,5]])) for a,b in ((-20,20),(20,30),(30,40),(40,50),(50,80)) for q in [m[(m.t==t)&m.arm_angle.between(a,b,inclusive='left')]] if len(q)>1500))
    print('tie by count group: 0-0 | 3-0,3-1,2-0 | 0-2,1-2 | full'); G=[((0,0),),((3,0),(3,1),(2,0)),((0,2),(1,2)),((3,2),)]
    for t in ty[:7]:
        for n,D in (('MLB',m),('Sim',o)): print(t,n,' '.join('%.2f'%np.corrcoef(q.a,q.v)[0,1] for g in G for q in [pd.concat([D[(D.t==t)&(D.balls==b)&(D.strikes==s)] for b,s in g])]))
    print('mean height given side (slices of the side miss, ft: <-1.2,-1.2,-.8,-.4,0,.4,.8,>1.2), height ft')
    for t in ('FF','SL','CU','CH'):
        for n,D in (('MLB',m),('Sim',o)): q=D[D.t==t]; print(t,n,' '.join('%+.2f'%v for v in q.groupby(pd.cut(q.a,[-9,-1.2,-.8,-.4,0,.4,.8,1.2,9])).v.mean()))
    print('two in a row, same type and batter: shared part of side, height, and of the slant (covariance): pair / own')
    for t in ('FF','SI','SL','ST','CU','CH'):
        r=[]
        for D in (M,O): q=D[(D.t==t)&(D.n>=15)].sort_values(['y','game_pk','at_bat_number','pitch_number']); z=q.shift(-1); k=(z.game_pk==q.game_pk)&(z.at_bat_number==q.at_bat_number)&(z.pitch_number==q.pitch_number+1); A,B=q[k],z[k]; own=(q.a*q.v).mean(); r.append('n %d side %.3f height %.3f slant %.4f of %.4f'%(k.sum(),np.corrcoef(A.a,B.a)[0,1],np.corrcoef(A.v,B.v)[0,1],((A.a*B.v).mean()+(A.v*B.a).mean())/2,own))
        print(t,' | '.join(r))
    print('by pitcher (400+ of a type a year): SD of the tie, luck removed; and of the axis; tie to spread')
    for t in ('FF','SL','CU','CH'):
        r=[]
        for D in (m,o): g=D[D.t==t].groupby(['y','pitcher']); g=[q for _,q in g if len(q)>=400]; R=np.array([np.corrcoef(q.a,q.v)[0,1] for q in g]); N=np.array([len(q) for q in g]); r.append('n %d mean %.2f true SD %.3f, 10th to 90th %.2f to %.2f'%(len(g),R.mean(),max(0,R.var()-((1-R**2)**2/N).mean())**.5,*np.quantile(R,[.1,.9])))
        print(t,' | '.join(r))
    print('own movement and location inside one pitcher and type (MLB): side place with arm-side break, height with ivb; tie after taking them out')
    for t in ('FF','SI','SL','CU','CH'):
        q=m[(m.t==t)&m.hv.notna()&m.ivb.notna()].copy(); g=q.groupby(['y','pitcher']); H=q.hv-g.hv.transform('mean'); I=q.ivb-g.ivb.transform('mean'); F=np.c_[H,I]; ra=q.a-F@np.linalg.lstsq(F,q.a,rcond=None)[0]; rv=q.v-F@np.linalg.lstsq(F,q.v,rcond=None)[0]; print(t,'%.2f %.2f, break and rise %.2f; after %.2f'%(np.corrcoef(q.a,H)[0,1],np.corrcoef(q.v,I)[0,1],np.corrcoef(H,I)[0,1],np.corrcoef(ra,rv)[0,1]))
