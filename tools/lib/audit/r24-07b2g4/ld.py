# 7b2g4: launch, speed and direction of the low balls, each alone and together: MLB's own through share in cells of the three, asked of our balls (598's 3).   python3 -W ignore ld.py ARM ..
from dd import *; lo=pd.read_pickle('/root/w/g4-low.pkl'); M=mlb(); M=M[(M.la<=9)&(M.yr<2026)].merge(lo[['game_pk','at_bat_number','pos','hit']],on=['game_pk','at_bat_number'],how='left'); M['thru']=~M.pos.between(1,6)*1.
LB=[-20,-8,0,5]; EB=[70,80,88,95,102]; DB=np.arange(-40,41,10.)
def cel(d): return np.digitize(d.la,LB),np.digitize(d.ev,EB),np.digitize(d.land.clip(-45,45),DB)
n=(5,6,10); print('MLB through of 1,000 %.0f'%(1000*M.thru.mean())); W=M.thru.values
for R in (True,False):
    p=M[M.R==R]; c=np.ravel_multi_index(cel(p),n); N=np.bincount(c,minlength=300)*1.; T_=np.bincount(c,weights=p.thru,minlength=300); q=((T_+3*p.thru.mean())/(N+3)).reshape(n); m0=(N/N.sum()).reshape(n)
    for a in AR4[1:]:
        x=sel(ours(a),'low',None,R) if False else ours(a); x=x[(x.la<=9)&(x.R==R)]; f=(np.bincount(np.ravel_multi_index(cel(x),n),minlength=300)/len(x)).reshape(n); base=(m0*q).sum(); al=[]
        for k in range(3): ax=tuple(j for j in range(3) if j!=k); r=f.sum(ax)/np.maximum(m0.sum(ax),1e-9); sh=[1,1,1]; sh[k]=-1; al.append(1000*((m0*r.reshape(sh)*q).sum()-base))
        g=m0.copy()
        for _ in range(60):
            for k in range(3): ax=tuple(j for j in range(3) if j!=k); sh=[1,1,1]; sh[k]=-1; g*=(f.sum(ax)/np.maximum(g.sum(ax),1e-12)).reshape(sh)
        print(' %s %-4s launch alone %+.1f, speed %+.1f, direction %+.1f; all three with MLB\'s ties %+.1f; together %+.1f; so the ties %+.1f'%('R' if R else 'L',a,*al,1000*((g*q).sum()-base),1000*((f*q).sum()-base),1000*((f-g)*q).sum()))
