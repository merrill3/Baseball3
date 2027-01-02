import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from my import *
m,info=mlb(); o=ours(); o=o[~o.high].reset_index(drop=True); o['lar']=np.round(o.la); ng=o.groupby('y').game.nunique().sum(); gm=m[m.fair].groupby('y').game.nunique().sum()
r7=o[o.route==7]; print('ours route 7 (in play past 45 degrees): n %d, a game %.2f | |p| pcts 1 10 50 90 99: %s | launch pcts 10 50 90: %s | ev pcts: %s'%(len(r7),len(r7)/ng,T(np.percentile(r7.p.abs(),[1,10,50,90,99])),T(np.percentile(r7.lar,[10,50,90])),T(np.percentile(r7.ev,[10,50,90]))))
print('MLB caught in foul territory (by the play\'s text): n %d, a game %.2f | launch pcts 10 50 90: %s | ev pcts %s'%(m.fterr.sum(),m.fterr.sum()/gm,T(np.percentile(m.la[m.fterr].dropna(),[10,50,90])),T(np.percentile(m.ev[m.fterr].dropna(),[10,50,90]))))
for nm,lo,hi,a,b in (('95 up, 25 up',95,999,25,91),('85-95, 10-25',85,95,10,25),('any speed, launch under 25',0,999,-90,25),('any speed, 25 to 40',0,999,25,40),('any, 40 up',0,999,40,91)):
    x=r7[(r7.ev>=lo)&(r7.ev<hi)&(r7.lar>=a)&(r7.lar<b)]; y=m[m.fterr&(m.ev>=lo)&(m.ev<hi)&(m.la>=a)&(m.la<b)]
    print(' %-28s ours a game %.3f (|p| median %.1f, 10th %.1f; share within 48 degrees %.0f of 100) | MLB a game %.3f'%(nm,len(x)/ng,x.p.abs().median() if len(x) else np.nan,np.percentile(x.p.abs(),10) if len(x) else np.nan,100*(x.p.abs()<48).mean() if len(x) else np.nan,len(y)/gm))
