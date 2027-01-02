import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v752/turn'); from steps import *
m=mlb(); o=ours(); M,U=prep(m),prep(o); out=open('/tmp/claude-0/s/436410762147/scratchpad/v752/turn/target_table.txt','w')
def P(*a):
    s=' '.join(str(x) for x in a); print(s); out.write(s+'\n')
P('TARGET: of 100 swings at each 1-mph step of bat speed over the hitter\'s own mean (50 mph up, within 10, own mean over all tracked swings; foul tips = missed). MLB 2024-26 (se: batter bootstrap) | ours seasons 631-634 (se: seasons)')
P('step            ',fmt(ST,'%5d'))
for k,kn in enumerate(('fastballs','breaking','off-speed')):
    (a,_,_,_,_),(ea,_,_,_,_)=curve(M[M.kind==k],True); (b,_,_,_,_),(eb,_,_,_,_)=curve(U[U.kind==k],False)
    P(kn,' share of swings in step: MLB',fmt([100*((M.kind==k)&(M.k==s)).sum()/(M.kind==k).sum() for s in ST],'%4.1f'))
    for j,r in enumerate(('missed','foul','fair')):
        P('  MLB  %-7s  '%r,fmt(a[:,j])); P('     se         ',fmt(ea[:,j],'%5.1f')); P('  ours %-7s  '%r,fmt(b[:,j])); P('     ours-MLB   ',fmt(b[:,j]-a[:,j],'%+5.1f'))
out.close()
fr=m[m.res==2]
for y in (2024,2025,2026): q=fr[fr.y==y]; print(y,'fair: tracked share %.1f ; EV tracked %.1f untracked %.1f ; 95+ share tracked %.1f untracked %.1f'%(100*q.bs.notna().mean(),q.ev[q.bs.notna()].mean(),q.ev[q.bs.isna()].mean(),100*(q.ev[q.bs.notna()]>=95).mean(),100*(q.ev[q.bs.isna()]>=95).mean()))
fo=m[m.res==1]; print('fouls: EV tracked %.1f untracked %.1f'%(fo.ev[fo.bs.notna()].mean(),fo.ev[fo.bs.isna()].mean()))
# bound: if untracked fair balls sit at +3 mph mean (sd 3.5), effect on fair share at +6
