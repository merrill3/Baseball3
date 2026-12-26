# More on grounders' direction (state.md 520f): shape, the bat's direction, topped amount and speed, and hitters' own curves.   python3 -I gbdir2.py DIR..
import sys,runpy,io,contextlib,numpy as np,pandas as pd
with contextlib.redirect_stdout(io.StringIO()): g=runpy.run_path(__file__.replace('gbdir2','gbdir'))
M,O,S,f=g['M'],g['O'],g['S'],g['f']
for n,d in (('MLB',M),('ours',O)): z=(d.p-d.p.mean())/d.p.std(); print(n,'mean %.1f sd %.1f skew %.2f kurt %.2f, middle %.1f, 10 25 75 90:'%(d.p.mean(),d.p.std(),(z**3).mean(),(z**4).mean()-3,d.p.median()),d.p.quantile([.1,.25,.75,.9]).round(1).tolist())
q=M[M.attack_direction.notna()]
for s in 'RL': u=q[q.stand==s]; b=np.polyfit(u.attack_direction,u.p,1); print('MLB',s,'n',len(u),'attack_direction mean %.1f sd %.1f, corr with pull %.2f, slope %.2f, left over %.1f'%(u.attack_direction.mean(),u.attack_direction.std(),np.corrcoef(u.attack_direction,u.p)[0,1],b[0],(u.p-np.polyval(b,u.attack_direction)).std()))
q=q.assign(ad=q.attack_direction*np.sign(np.corrcoef(q.attack_direction,q.p)[0,1])); print('MLB pull angle by the bat direction (fifths; mean, sd, share past 40, share at -16..8):')
for k,u in q.groupby(pd.qcut(q.ad,5)): print('   ',k,'%.1f %.1f %.1f %.1f'%(u.p.mean(),u.p.std(),100*(u.p>40).mean(),100*u.p.between(-16,8).mean()),'|',f(S(u.p)))
for n,d in (('MLB',M),('ours',O)):
    c=d.groupby('batter').p.agg(['mean','size']); ok=c[c['size']>=100].copy(); ok['q']=pd.qcut(ok['mean'],5,labels=False); e=d.join(ok.q,on='batter')
    for k in (0,2,4): u=e[e.q==k]; print(n,'hitters, fifth %d by pull: mean %.1f sd %.1f |'%(k+1,u.p.mean(),u.p.std()),f(S(u.p)))
    for t in ('FF','SI','SL','CH','CU'): u=d[d.pitch_type.replace({'KC':'CU'})==t]; print(n,t,'mean %.1f sd %.1f past 40: %.1f'%(u.p.mean(),u.p.std(),100*(u.p>40).mean()))
