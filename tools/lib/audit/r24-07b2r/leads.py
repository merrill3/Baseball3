# 7b2r (549), Part 1.3: MLB's leads as Savant publishes them (fetch49.sh), weighted by pitches, 10 25 50 75 90 of 100 of runners; by sprint speed; ours beside them.   python3 -W ignore leads.py
import json,pandas as pd,numpy as np
def rd(y,b,m): t=open('/root/w/lead/lead-%d-%s-%s.html'%(y,b,m)).read(); return pd.DataFrame(json.JSONDecoder().raw_decode(t[t.find('const data = [')+13:])[0]).assign(y=y)
def wq(x,w,q=(.1,.25,.5,.75,.9)): x,w=np.asarray(x,float),np.asarray(w,float); k=np.isfinite(x); x,w=x[k],w[k]; o=np.argsort(x); c=(np.cumsum(w[o])-w[o]/2)/w.sum(); return ' '.join('%5.1f'%v for v in np.interp(q,c,x[o]))+'  mean %5.2f'%((x*w).sum()/w.sum())
for b,n in (('2B','off first'),('3B','off second')):
    for y in (2024,2025,2026):
        for m in ('Hold','All'):
            d=rd(y,b,m); p,s=d.r_primary_lead.astype(float),d.r_secondary_lead.astype(float); print('%-10s %d %-4s pitches %6d | first move %s | release %s'%(n,y,m,d.n_init.sum(),wq(p,d.n_init),wq(s,d.n_init)))
    d=pd.concat([rd(y,b,'Hold') for y in (2024,2025,2026)]); v=d.r_sprint_speed_top50percent.astype(float); s=d.r_secondary_lead.astype(float); print('   at release by sprint speed (under 26, 26 to 27, 27 to 28, 28 to 29, 29 up):',' '.join('%.1f'%np.average(s[k],weights=d.n_init[k]) for k in [(v<26),(v>=26)&(v<27),(v>=27)&(v<28),(v>=28)&(v<29),v>=29]))
print('ours at contact (.4 s after release): off first 18, off second 26 ft, +1 ft a SD of Baserunning, moving 5 ft/s; at release, as it walks, 16 and 24')
