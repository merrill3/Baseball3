import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from my import *
m,info=mlb(); o=ours(); o=o[~o.high].reset_index(drop=True); o['lar']=np.round(o.la)
gm=m[m.fair].groupby('y').game.nunique(); go=o.groupby('y').game.nunique()
a=m[m.fair&~m.fterr&(m.ev>=95)&(m.la>=25)]; b=o[(o.route==6)&(o.ev>=95)&(o.lar>=25)]
print('FAIR hard air balls (95 up, launch 25 up), no bat tracking needed. launch: MLB mean %.1f SD %.1f pcts %s | ours mean %.1f SD %.1f pcts %s'%(a.la.mean(),a.la.std(),T(np.percentile(a.la,[10,25,50,75,90])),b.lar.mean(),b.lar.std(),T(np.percentile(b.lar,[10,25,50,75,90]))))
print(' exit speed: MLB mean %.1f pcts %s | ours mean %.1f pcts %s'%(a.ev.mean(),T(np.percentile(a.ev,[10,50,90])),b.ev.mean(),T(np.percentile(b.ev,[10,50,90]))))
for l,h in ((25,32),(32,40),(40,50),(50,95)):
    x=[((g.ev>=95)&(g.la>=l)&(g.la<h)&g.fair&~g.fterr).sum()/gm[y] for y,g in m.groupby('y')]; z=[((g.ev>=95)&(g.lar>=l)&(g.lar<h)&(g.route==6)).sum()/go[y] for y,g in o.groupby('y')]
    print(' launch %d to %d, 95 up, fair a game: MLB %.2f (%.2f) | ours %.2f (%.2f) | ratio %.2f'%(l,h,np.mean(x),np.std(x,ddof=1)/np.sqrt(3),np.mean(z),np.std(z,ddof=1)/2,np.mean(z)/np.mean(x)))
for l,h in ((25,32),(32,40),(40,50),(50,95)):
    x=[((g.la>=l)&(g.la<h)&g.fair&~g.fterr).sum()/gm[y] for y,g in m.groupby('y')]; z=[((g.lar>=l)&(g.lar<h)&(g.route==6)).sum()/go[y] for y,g in o.groupby('y')]
    xs=m[m.fair&~m.fterr&(m.la>=l)&(m.la<h)]; zs=o[(o.route==6)&(o.lar>=l)&(o.lar<h)]
    print(' launch %d to %d, all fair a game: MLB %.2f | ours %.2f | 95-up share MLB %.1f ours %.1f | exit speed mean, 10/50/90: MLB %.1f %s | ours %.1f %s'%(l,h,np.mean(x),np.mean(z),100*(xs.ev>=95).mean(),100*(zs.ev>=95).mean(),xs.ev.mean(),T(np.percentile(xs.ev.dropna(),[10,50,90])),zs.ev.mean(),T(np.percentile(zs.ev,[10,50,90]))))
