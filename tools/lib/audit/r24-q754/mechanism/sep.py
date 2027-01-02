import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v754/mechanism'); from sim import *
RH=np.load(S+'/RH.npy')
def sl(dv,y,w=None):
    i=np.abs(dv)<=6; x=dv[i]; y=y[i]; return np.polyfit(x,y,1)[0]
m=pd.read_pickle('/tmp/claude-0/s/436410762147/scratchpad/v752/turn/mlb.pkl')
q=m[m[['bs','ins','mph','z']].notna().all(axis=1)&(m.bs>=50)]
g=q.groupby('unit').bs; q=q.assign(d=q.bs-q.unit.map(g.mean()),nu=q.unit.map(g.size())); q=q[(q.nu>=50)&(q.d.abs()<=10)]
h=q[(q.kind==0)&(q.ins.abs()<=.558)&q.z.between(1.83,3.17)&(q.st<2)]
base=outcome(); a=.3; f=np.exp(-a*z-a*a); h1w=outcome(off=d['mean']+(d['woff']-d['mean'])*f,wide=d['wide']*f); h2=outcome(reach=RH)
print('fastballs in the heart, under two strikes: slope per mph (within 6) of missed | foul | fair of 100 swings, by pitch speed; and missed at the mean')
for lab,lo,hi in (('under 93',0,93),('93 to 96',93,96),('96 up',96,130)):
    hm=h[(h.mph>=lo)&(h.mph<hi)]; i=heart&(d['mph']>=lo)&(d['mph']<hi)
    L=['MLB %+.2f %+.2f %+.2f (miss %.1f)'%(*(sl(hm.d.values,100.*(hm.res==j).values) for j in range(3)),100*(hm.res==0).mean())]
    for nm,o in (('ours',base),('H2 no floor',h2),('H1 as written .3',h1w)):
        L.append('%s %+.2f %+.2f %+.2f (miss %.1f)'%(nm,*(sl(dd[i],100*o[j][i]) for j in range(3)),100*o[0][i].mean()))
    print('  %-9s'%lab,' | '.join(L))
# MLB: among touched, at the same depth: is the fair share's rise with bat speed there on both sides of the ball? launch of fouls says which side
t=h[(h.res>0)&h.la.notna()]
for lab,lo,hi in (('steps -6..-4',-6,-4),('steps -3..-1',-3,-1),('steps +1..+3',1,3),('steps +4..+6',4,6)):
    s=t[(np.round(t.d)>=lo)&(np.round(t.d)<=hi)]; fo=s[s.res==1]
    print('  MLB %-13s of 100 read contacts: foul with launch under 0: %.1f, foul 0 to 25: %.1f, foul over 25: %.1f, fair %.1f'%(lab,100*((s.res==1)&(s.la<0)).mean(),100*((s.res==1)&(s.la>=0)&(s.la<=25)).mean(),100*((s.res==1)&(s.la>25)).mean(),100*(s.res==2).mean()))
# ours the same (recorded)
i0=heart&touched
for lab,lo,hi in (('steps -6..-4',-6,-4),('steps -3..-1',-3,-1),('steps +1..+3',1,3),('steps +4..+6',4,6)):
    i=i0&(k>=lo)&(k<=hi); fo=(r<6); la=d['la']
    print('  ours %-13s of 100 contacts: foul with launch under 0: %.1f, foul 0 to 25: %.1f, foul over 25: %.1f, fair %.1f'%(lab,100*(fo&(la<0))[i].mean(),100*(fo&(la>=0)&(la<=25))[i].mean(),100*(fo&(la>25))[i].mean(),100*(r>=6)[i].mean()))
