# The miss against the catcher's target, from Open Command (Tom Kim, open-command.com, CC BY-NC-SA 4.0; data stays outside the repository). state.md 523c.
# G = glove as seen, F = its fitted target. Aim lies between what the glove explains (cov2/var: too low when the glove is noisy) and cov(place, glove) (right if he aims where it is shown).   python3 -I octarget.py CACHE.pkl
import pandas as pd,numpy as np,glob,sys,os; from multiprocessing import Pool
R='/root/b3-audit/'
def yr(y):
    t=pd.read_csv(R+'opencommand/%d/targets.csv.gz'%y,usecols=['game_pk','play_id','naive_x_in','naive_z_in','inferred_x_in','inferred_z_in','plausible','plate_x_in','plate_z_in']); p=pd.read_csv(R+'opencommand/%d/pbp_info.csv.gz'%y,usecols=['game_pk','play_id','game_type','vx0','vy0']); t=t.merge(p,on=['game_pk','play_id']); t=t[(t.game_type=='R')&t.vy0.notna()]
    C='game_pk pitcher batter stand p_throws balls strikes pitch_type arm_angle vx0 vy0 pc events'.split(); m=pd.concat([pd.read_csv(f,sep='\t',usecols=C,low_memory=False) for f in glob.glob(R+'ruled/pitches-%d-*'%y)])
    m["arm_angle"]=pd.to_numeric(m.arm_angle,errors="coerce"); m["pc"]=pd.to_numeric(m.pc,errors="coerce")
    for d in (t,m): d['k1']=(d.vx0*1e4).round(); d['k2']=(d.vy0*1e4).round()
    n=len(m); m=m.merge(t.drop(columns=['vx0','vy0','play_id','game_type']).drop_duplicates(['game_pk','k1','k2']),on=['game_pk','k1','k2']); print(y,'ours',n,'matched',len(m),'with a target %.3f'%(m.inferred_x_in.notna().mean()),flush=True); m['y']=y; return m
def prep(m):
    m=m[m.inferred_x_in.notna()&m.plausible].reset_index(drop=True); m['t']=m.pitch_type.replace({'KC':'CU','CS':'CU'}); s=np.where(m.p_throws=='R',-1.,1.)/12
    for a,b,c in (('p','plate_x_in','plate_z_in'),('g','naive_x_in','naive_z_in'),('f','inferred_x_in','inferred_z_in')): m[a+'x']=m[b]*s; m[a+'z']=m[c]/12
    K=['y','pitcher','t','balls','strikes','stand']; g=m.groupby(K); m['n']=g.px.transform('size'); k=np.sqrt(m.n/(m.n-1).clip(lower=1)); ph=np.radians(m.groupby(['y','pitcher']).arm_angle.transform('median')+15); c,z=np.cos(ph),np.sin(ph)
    for a in 'pgf':
        X=(m[a+'x']-g[a+'x'].transform('mean'))*k; Z=(m[a+'z']-g[a+'z'].transform('mean'))*k; m[a+'L']=X*c+Z*z; m[a+'X']=-X*z+Z*c
    return m[ph.notna()]
def split(q): # within the cell: total, aim low/high, miss high/low, along then across
    r=[]
    for a in ('L','X'):
        T=(q['p'+a]**2).mean(); D=np.c_[q.gL,q.gX]; b=np.linalg.lstsq(D,q['p'+a],rcond=None)[0]; lo=((D@b)**2).mean(); hi=(q['p'+a]*q['g'+a]).mean(); r+=[T**.5,lo**.5,max(0,hi)**.5,(T-lo)**.5,max(0,T-hi)**.5]
    return r
if __name__=='__main__':
    c=sys.argv[1]
    if os.path.exists(c): M=pd.read_pickle(c)
    else:
        with Pool(3) as P: M=prep(pd.concat(P.map(yr,(2024,2025,2026))))
        M.to_pickle(c)
    q0=M[M.n>=15]; print(len(M),len(q0)); H='along: total, aim low-high, miss high-low | across: the same'
    fm=lambda r:'%.2f, %.2f-%.2f, %.2f-%.2f | %.2f, %.2f-%.2f, %.2f-%.2f'%tuple(r); print(H)
    for t in ('FF','SI','FC','SL','ST','CU','CH','FS'): q=q0[q0.t==t]; e=np.c_[q.pL-q.fL,q.pX-q.fX]; print(t,fm(split(q)),'| miss tie on its own axes %.2f'%np.corrcoef(e.T)[0,1],'| past 2, 3 SD along %.1f %.2f across %.1f %.2f'%tuple(100*(abs(e[:,i])>j*e[:,i].std()).mean() for i in (0,1) for j in (2,3)),'| slope of place on glove %.2f %.2f'%((q.pL*q.gL).mean()/(q.gL**2).mean(),(q.pX*q.gX).mean()/(q.gX**2).mean()))
    print('by year FF, CU:',' || '.join('%s %d %s'%(t,y,fm(split(q0[(q0.t==t)&(q0.y==y)]))) for t in ('FF','CU') for y in (2024,2025,2026)))
    print('by count')
    for t in ('FF','SL','CU','CH'):
        for b,s in ((0,0),(1,1),(0,2),(1,2),(2,0),(3,1),(3,2)):
            q=q0[(q0.t==t)&(q0.balls==b)&(q0.strikes==s)]
            if len(q)>3000: print(' ',t,'%d-%d'%(b,s),len(q),fm(split(q)))
