# 3(b): the hitter's own mean by season (757) against pooled over three years (755): A's slope, B's ratio of the SD at +4 to -4
import sys,numpy as np; sys.path.insert(0,__file__.rsplit('/',1)[0]); from lib2 import *
m=load(); f=lambda a,fm='%6.2f':' '.join(fm%v for v in a); out={}
cut=None
for nm,season in (('by season (757)',True),('pooled over the three years (755)',False)):
    S=Rows(m,season,cut); cut=S.cut if cut is None else cut; Hh=Holder(S); t=S.t; J=((S.gy==2026)|(S.go==1)).astype(float); wt=np.bincount(t['st'],minlength=9)/len(t['st'])
    print('\n==',nm,'| touched balls in the steps',len(t['st']),'| hitters with a mean: %d'%len(np.unique(t['hu'])),'| SD of d over touched balls %.3f'%t['d'].std(),'| share of balls by step',f(100*wt,'%4.1f'))
    for sn,mg in (('all',np.ones(S.ng)),('judged',J)):
        a,b=Hh.both(mg,quant=False)
        for hn,R in (('plain',a),('borrowing',b)):
            sl=line(R['fair'],wt); sf=line(R['foul25'],wt); sb=line(R['turnSD'],wt); out[(nm,sn,hn)]=(sl[0],(R['fair'][6]-R['fair'][2])/8,sf[0],R['turnSD'][6]/R['turnSD'][2],sb[0],R['fair'],R['turnSD'])
            print('  %-6s %-9s fair'%(sn,hn),f(R['fair']),'| slope over nine steps %+.3f a mph, level %.2f; from -4 to +4 %+.3f a mph'%(sl[0],sl[1],(R['fair'][6]-R['fair'][2])/8))
            print('  %-6s %-9s fouls 25 up'%(sn,hn),f(R['foul25']),'| slope %+.3f'%sf[0])
            print('  %-6s %-9s turn SD'%(sn,hn),f(R['turnSD']),'| SD at +4 over SD at -4 %.4f | slope %+.3f a mph'%(R['turnSD'][6]/R['turnSD'][2],sb[0]))
k=list(out); print()
for sn in ('all','judged'):
    for hn in ('plain','borrowing'):
        a=out[('by season (757)',sn,hn)]; b=out[('pooled over the three years (755)',sn,hn)]
        print(sn,hn,': pooled less by season: fair slope nine steps %+.3f (%.3f to %.3f), -4 to +4 %+.3f (%.3f to %.3f); fouls slope %+.3f; SD ratio %+.4f (%.4f to %.4f); largest row move fair %.2f, SD %.2f'%(b[0]-a[0],a[0],b[0],b[1]-a[1],a[1],b[1],b[2]-a[2],b[3]-a[3],a[3],b[3],np.abs(b[5]-a[5]).max(),np.abs(b[6]-a[6]).max()))
# how far apart the two d's are, ball by ball
S=Rows(m,True); d1,_=own_d(m,True); d2,_=own_d(m,False); i=np.isfinite(d1)&np.isfinite(d2); print('swings with both: %d; d by season less d pooled: SD %.3f mph; correlation %.4f; a hitter-season\'s mean less the hitter\'s three-year mean, SD over swings %.3f'%(i.sum(),(d1-d2)[i].std(),np.corrcoef(d1[i],d2[i])[0,1],(d1-d2)[i].std()))
s1=np.clip(np.round(d1[i]/2),-5,5); s2=np.clip(np.round(d2[i]/2),-5,5); print('swings whose step is the same both ways, of 100: %.1f'%(100*(s1==s2).mean()))
