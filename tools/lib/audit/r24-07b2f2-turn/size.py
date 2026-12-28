# 7b2f2: the rule sized on Savant's estimates (r24-07b2f2b's plays, six seasons; never on how many doubles): the ramp's two ends and its height, by profile. For every pair of ends the ramp and 50 ft of throw are fitted beside Savant's own logit; the curve of the log likelihood says how well the ends are pinned. Then the height in seconds: the ramp's logit over what a second of the runner's time is worth in Savant's logit.   python3 -W ignore size.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2f2b'); from years_lib import *
P={'b2':'second, the batter','s13':'first to third','s2h':'second to home'}; D={k:mid(J[J.kind==k]) for k in P}; D['s2h low']=D['s2h'][D['s2h'].low==1]; C=lambda k:['lg','lg2']+([] if k=='b2' else ['two'])
rp=lambda d,a,b:np.clip((d.A-a)/(b-a),0,1); F=[0,15,30,45,60,75,90]; T=[75,90,105,120,135,150,165]
L={}
for k,d in D.items():
    for a in F:
        for b in T:
            if b<=a: continue
            q=d.assign(rmp=rp(d,a,b)); c,e,l=fit(q,C(k)+['rmp','len']); L[k,a,b]=(l,c['rmp'],e['rmp'])
    m=max(v[0] for (z,a,b),v in L.items() if z==k); print('\n%s, n %d: log likelihood short of the best, by where the ramp starts (down) and is whole (across); 2 is one error and a bit (68 %% of a pair is 1.15)'%(P.get(k,k),len(d))); print('      '+' '.join('%5d'%b for b in T))
    for a in F: print('  %3d '%a+' '.join('%5.1f'%(m-L[k,a,b][0]) if (k,a,b) in L else '    .' for b in T))
print('\nsecond and first to third together: short of the best (68 %: 1.15; 95 %: 3.0)'); G={(a,b):L['b2',a,b][0]+L['s13',a,b][0] for a in F for b in T if b>a}; m=max(G.values()); print('      '+' '.join('%5d'%b for b in T))
for a in F: print('  %3d '%a+' '.join('%5.1f'%(m-G[a,b]) if (a,b) in G else '    .' for b in T))
print('\nheight, logit (error), and seconds: over the last 90 ft at speed to the whole way')
for k,ft in (('b2',180),('s13',170),('s2h',165),('s2h low',165)):
    z=k[:3]; d=J[(J.kind==z.strip())&J.pr.between(.05,.95)&J.pf.between(.05,.95)&J.vr.notna()]; s=np.polyfit(d.vr,lgt(d.pf)-lgt(d.pr),1)[0]; t=[90/27.5**2,ft/27.5**2]
    for a,b in ((60,120),(45,105),(30,120),(60,105),(45,120)): l,c,e=(lambda q:(lambda r:(r[2],r[0]['rmp'],r[1]['rmp']))(fit(q,C(k)+['rmp','len'])))(D[k].assign(rmp=rp(D[k],a,b))); print('  %-8s ramp %3d to %3d: %+.2f (%.2f) | %.2f (%.2f) to %.2f (%.2f) s'%(k,a,b,c,e,c/s*t[0],e/s*t[0],c/s*t[1],e/s*t[1]))
