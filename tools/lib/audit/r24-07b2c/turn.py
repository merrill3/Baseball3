# 7b2c, 1.1 once more: how far fast chops were turned; and is the reading's noise what fakes it?   python3 turn.py OURS.f32 ..
from lib import *
m=mlb((2024,2025,2026)); m=m[m.fair&m.la.notna()&m.ev.notna()&m.aa.notna()&m.bat_speed.notna()]; o=ours(*sys.argv[1:]); o=o[o.r==2]
for n,d in (('MLB',m),('ours',o),('ours, attack read 3 off',o.assign(aa=o.aa+np.random.default_rng(1).normal(0,3,len(o))))):
    for t,k in (('fast chops (below -25, 80 up)',(d.la<-25)&(d.ev>=80)),('90 up',(d.la<-25)&(d.ev>=90)),('below -40, 80 up',(d.la<-40)&(d.ev>=80))): q=d[k]; print('%-24s %-30s %5.2f of 100 | turn 10 50 90 %%: %s | attack below -5: %.0f %%, above 5: %.0f %% | pitch above 2.8 ft: %.0f %%'%(n,t,100*len(q)/len(d),' '.join('%.0f'%x for x in (q.la-q.aa).quantile([.1,.5,.9])),100*(q.aa<-5).mean(),100*(q.aa>5).mean(),100*(q.z>2.8).mean()))
    s=d.ev/(1.2242*d.bat_speed+.2018*d.release_speed); u=d.la-d.aa; print('   95 % keep, at a turn of -45, -35, -25, -5 | 25, 35, 45, 55:',' '.join('%.2f'%s[(u>=c-5)&(u<c+5)].quantile(.95) for c in (-45,-35,-25,-5,25,35,45,55)))
