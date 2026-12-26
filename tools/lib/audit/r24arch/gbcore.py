# What the bent rule still misses, by bat direction and by side (state.md 520h).   python3 -I gbcore.py CACHE2.pkl
import sys,io,contextlib,runpy,numpy as np
sys.argv=['x',sys.argv[1]]
src=open('/home/user/Baseball3/tools/lib/audit/r24arch/gbcurve.py').read().split("for form,x0 in")[0]; exec(src)
x=[-8.734,2.129,.688,1.944,5.296,26.234]; o=out(x,'bend'); ok=np.abs(o)<=45; F=np.arange(-46,47,4); g=lambda v:' '.join('%4.1f'%y for y in np.histogram(v,F)[0]/max(len(v),1)*100)
r=2.375*np.hypot(q.hc_x-126,205-q.hc_y).values; ev=q.launch_speed.values
print('from -46 by 4, pull +'); 
for lo in (-20,-10,-5,0,5,10): i=(ad>=lo)&(ad<lo+5); print(lo,'MLB ',g(p[i&fair])); print(lo,'rule',g(o[i&ok]))
for n,s in (('R','R'),('L','L')): i=(q.stand==s).values; print(n,'MLB bats: direction mean %.1f, fair %.1f; ball mean %.1f'%(ad[i].mean(),ad[i&fair].mean(),p[i&fair].mean())); print('  outs in the infield',g(p[i&fair&(r<200)])); print('  past 200 ft',g(p[i&fair&(r>=200)]))
i=fair; print('hits past 200 ft at 95+ mph',g(p[i&(r>=200)&(ev>=95)]))
