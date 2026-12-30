# 7b2u19 part 3: by the pitcher's hand, season by season, ordinary tries and all tries, and 683 to 686 against 675 to 682.   python3 -W ignore byhand687.py > out/byhand.txt
from lib687 import *
num=lambda x:pd.to_numeric(x,errors='coerce'); M=lists(); COL=['lead','T2','gain','d','out','share']; NAME=dict(lead='lead, ft',T2='feet off at release',gain='gain, ft',d='feet to go at the catch',out='caught of 100',share='tries off left-handers of 100')
def rows(k,ordi):
    if ordi: k=k[k.T2-OM['mean']<6]
    r={}
    for c in COL:
        if c=='share': r[c]=(100*k.left.mean(),0,100*k.left.mean()); continue
        if c not in k: continue
        a,b=[k[c][k.left==h].mean()*(100 if c=='out' else 1) for h in (1,0)]; r[c]=(a,b,a-b)
    return r
tb={}
for y in (2024,2025,2026):       # the lead and the gain: Savant's season tables, all tries
    r={}
    for c,f in (('lead','r_primary_lead_sbx'),('gain','r_sec_minus_prim_lead_sbx')):
        z=[]
        for h in 'LR': t=pd.read_csv('/root/w/sv/run-2B-%d-All-%s.csv'%(y,h),encoding='utf-8-sig'); w=num(t.n_sb)+num(t.n_cs); v=num(t[f]); q=(w>0)&v.notna(); z.append((w*v)[q].sum()/w[q].sum())
        r[c]=(*z,z[0]-z[1])
    tb[y]=r
U={'MLB':[(y,g) for y,g in M.groupby('y')]}
for a,S in (('e4',S12),('e4h',S8)): k=oursT(a,S); U[a]=[(S[i],g) for i,(_,g) in enumerate(k.groupby('y'))]
se=lambda v:np.std(v,ddof=1)/len(v)**.5
for ordi in (1,0):
    print('ORDINARY TRIES (no handed start)' if ordi else 'ALL TRIES'); R={}
    for a,G in U.items():
        R[a]=[rows(g,ordi) for _,g in G]
        if a=='MLB': [r.update(tb[y]) for r,(y,_) in zip(R[a],G)]
    for c in COL:
        print(' '+NAME[c]+(' (MLB: all tries, season tables)' if c in ('lead','gain') else ''))
        for a in U:
            v=np.array([r[c] for r in R[a]]); m=v.mean(0); print('  %-4s L %.2f R %.2f, less %+.2f (%.2f) | by %s %s'%(a,*m,se(v[:,2]),'year' if a=='MLB' else 'season',' '.join('%+.2f'%z for z in v[:,2])))
            if a=='e4':
                for n,j in (('left',0),('less',2)): p,q=v[:8,j],v[8:,j]; print('       675-682 against 683-686, %s: %.2f, %.2f: %+.2f, %+.1f errors'%(n,p.mean(),q.mean(),q.mean()-p.mean(),(q.mean()-p.mean())/np.hypot(se(p),se(q))))
