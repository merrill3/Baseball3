import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v752/turn'); from common import *
m=mlb(); o=ours(); SI,HT=thirds(m); print('n MLB',len(m),np.bincount(m.res),'tip',int(m.tip.sum()),'blocked',int(m.blocked.sum()),'| ours',len(o),np.bincount(o.res)); print('thirds',SI.round(3),HT.round(2))
m=cuts(m,SI,HT); o=cuts(o,SI,HT); m['one']=1; o['one']=1
a=boot_shares(m,'one',[1])[1]; b=season_shares(o,'one',[1])[1]
print('MLB miss/foul/fair',fmt(a[0]),'se',fmt(a[1],'%.2f'),'| ours',fmt(b[0]),'se',fmt(b[1],'%.2f'))
mt=m.assign(res=np.where(m.tip,1,m.res)); print('tips as fouls',fmt(boot_shares(mt,'one',[1])[1][0]))
print('MLB by year',[fmt(100*np.bincount(m.res[m.y==y],minlength=3)/(m.y==y).sum()) for y in (2024,2025,2026)])
print('no pitch type of 100 MLB',100*m.nopt.mean(),'mph missing',100*m.mph.isna().mean())
for nm,key,vals,names in (('kind','kind',[0,1,2],'fast break off'.split()),('speed class','v',range(6),'f<93 f93-96 f96+ s<80 s80-86 s86+'.split()),('side','sd',range(3),'out mid in'.split()),('height','ht',range(3),'low mid high'.split()),('strikes','st',range(3),'0 1 2'.split())):
    A=boot_shares(m[m[['mph','ins','z']].notna().all(axis=1)] if key in('v','sd','ht') else m,key,vals); Bq=season_shares(o,key,vals)
    for v,n in zip(vals,names): print('  %-12s %-8s MLB miss %5.1f (%.1f) foul %5.1f fair %5.1f | ours miss %5.1f (%.1f) foul %5.1f fair %5.1f | diff miss %+.1f  shares of swings %4.1f %4.1f'%(nm,n,A[v][0][0],A[v][1][0],A[v][0][1],A[v][0][2],Bq[v][0][0],Bq[v][1][0],Bq[v][0][1],Bq[v][0][2],Bq[v][0][0]-A[v][0][0],100*(m[key]==v).mean(),100*(o[key]==v).mean()))
# slow pitches finer: by kind within slow and by 3-mph step
for k,n in ((1,'breaking'),(2,'off-speed')):
    print(n,'miss share by mph bin: MLB | ours | n share')
    for a_,b_ in ((60,74),(74,77),(77,80),(80,83),(83,86),(86,89),(89,99)):
        x=m[(m.kind==k)&(m.mph>=a_)&(m.mph<b_)]; yq=o[(o.kind==k)&(o.mph>=a_)&(o.mph<b_)]; print('   %d-%d  %5.1f | %5.1f | %4.1f %4.1f'%(a_,b_,100*(x.res==0).mean(),100*(yq.res==0).mean() if len(yq)>30 else np.nan,100*len(x)/(m.kind==k).sum(),100*len(yq)/(o.kind==k).sum()))
# MLB pitch-type detail inside 'breaking': share of swings by pitch type can't be printed by name? (pitch type codes are not personal) -> ours types
print('ours type share of swings',fmt(100*np.bincount(o.type.round().astype(int),minlength=8)/len(o)))
