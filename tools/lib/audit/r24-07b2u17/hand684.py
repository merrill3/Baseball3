# 7b2u17: by the pitcher's hand on ALL tries, as Savant's season tables read them: lead, feet at release, gain, caught (errors: seasons left out in turn; MLB: its years).   python3 -W ignore hand684.py ARM ..
import lib684,sys; from lib684 import *; import lib674 as Q
S=list(range(675,683)); num=lambda x:pd.to_numeric(x,errors='coerce')
def show(n,rows):               # rows: one dict a season
    print('  %-4s'%n+' | '.join('%s L %.2f R %.2f, less %+.2f (%.2f)'%(k,*[np.mean([r[k][h] for r in rows]) for h in (0,1)],np.mean(z:=[r[k][0]-r[k][1] for r in rows]),np.std(z,ddof=1)/len(z)**.5) for k in rows[0]),flush=True)
rows=[]
for y in (2024,2025,2026):
    r={}
    for h in 'LR':
        d=pd.read_csv('/root/w/sv/run-2B-%d-All-%s.csv'%(y,h),encoding='utf-8-sig'); w=num(d.n_sb)+num(d.n_cs)
        for k,c in (('lead','r_primary_lead_sbx'),('release','r_secondary_lead_sbx'),('gain','r_sec_minus_prim_lead_sbx')): x=num(d[c]); q=(w>0)&x.notna(); r.setdefault(k,[]).append((w*x)[q].sum()/w[q].sum())
    rows.append(r)
show('MLB',rows)
for a in sys.argv[1:]:
    T=Q.oursT(a,S); rows=[]
    for y,g in T.groupby('y'): L=g.left==1; rows.append({k:[f(g[L]),f(g[~L])] for k,f in (('lead',lambda z:(z.T2-z.gain).mean()),('release',lambda z:z.T2.mean()),('gain',lambda z:z.gain.mean()),('caught',lambda z:100*z.out.mean()))})
    show(a,rows)
