# 7b2f9 (651), part 4: what each join keeps of the listed infield plays, by infielder, result, speed.   python3 -I -W ignore keep.py
import pandas as pd,numpy as np
a=pd.read_pickle('/root/w/oab.pkl'); o=a[a.pos<7].copy(); j=pd.read_pickle('/root/w/jb.pkl'); q=j[j.pos<7]
KEY='y mo fid pos stand hit err mph home'.split(); o['old']=~o.duplicated(KEY,keep=False)&(o.way!='Back')
old=pd.read_pickle('/root/w/j.pkl'); ok=old.rename(columns={'id':'fid'})[KEY].assign(z=1).drop_duplicates(KEY); ok['fid']=ok.fid.astype(float); o['fid']=o.fid.astype(float); o=o.merge(ok,on=KEY,how='left'); o['old']&=o.z.eq(1)
o['res']=np.select([o.hit==1,o.err==1],['hit','error'],'out'); o['sp']=pd.cut(o.mph,[0,60,75,85,95,130],right=False,labels=['<60','60','75','85','95+']); N={3:'1B',4:'2B',5:'3B',6:'SS'}
print('listed infield plays %d; old join keeps %.1f, new %.1f of 100'%(len(o),100*o.old.mean(),100*o.joined.mean()),'| by year new',(100*o.groupby('y').joined.mean()).round(1).to_dict())
print('of 100 kept, old; new (listed)'); print('         ','  '.join('%-20s'%s for s in o.sp.cat.categories))
for p in (5,6,4,3):
    for r in ('out','error','hit'): z=o[(o.pos==p)&(o.res==r)]; print('  %s %-6s'%(N[p],r),'  '.join('%4.0f; %4.0f (%5d)   '%(100*x.old.mean(),100*x.joined.mean(),len(x)) for x in [z[z.sp==s] for s in o.sp.cat.categories]))
g=(q.tp-q.wp).abs()
for n,k in (('outs',(q.hit==0)),('infield hits',(q.hit==1)&(q.pos_<7)),('hits through',(q.hit==1)&(q.pos_>=7))):
    k&=q.launch_angle<10; print('  %-13s n %6d  apart 10 25 50 75 90 99: %s | over 25 degrees %.2f of 100, over 15 %.2f'%(n,k.sum(),' '.join('%.1f'%v for v in np.nanpercentile(g[k],[10,25,50,75,90,99])),100*(g[k]>25).mean(),100*(g[k]>15).mean()))
g=(old.tp-old.wp).abs(); k=(old.hit==1)&(old.hit_location>=7)&(old.launch_angle<10); print('  old join, hits through n %d over 25 degrees %.2f of 100'%(k.sum(),100*(g[k]>25).mean()))
x=q[(q.hit==0)&(q.launch_angle<10)]; print('outs and errors: the fielder Savant lists is the one the pitch file names, of 100: %.1f'%(100*(x.pos==x.pos_).mean()))
