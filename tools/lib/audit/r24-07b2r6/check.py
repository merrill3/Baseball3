# 7b2r6b: is Savant's chance backed out rightly; contested throws by place; what each reading would need of ours.   python3 -W ignore check.py > out/check.txt
from savant import *
j,q,E=joined(); E=E[E.kind=='s13']; print("Savant's chance backed out from the runner's and from the fielder's runs, first to third, by result: plays; chance 1 50 99 of 100; share outside 0 to 1; the two differ, middle and 95 of 100")
for r in ('Safe','Hold','Out'): x=E[E.res==r]; d=(x.pr-x.pf).abs(); print('  %-5s %6d; %s; %.3f; %.3f %.3f'%(r,len(x),' '.join('%.3f'%v for v in x.pp.quantile([.01,.5,.99])),((x.pp<-.005)|(x.pp>1.005)).mean(),d.median(),d.quantile(.95)))
print('raw runner runs, 1 50 99: '+'; '.join('%s %s'%(r,' '.join('%.3f'%v for v in E[E.res==r].rr.quantile([.01,.5,.99]))) for r in ('Safe','Hold','Out')))
g=j[j.kind=='s13']; print("made it by chance, tenths, every field: chance / made it: "+' | '.join('%.2f/%.2f [%d]'%(z.pp.mean(),z.made.mean(),len(z)) for z in [g[(g.pp>=a/10)&(g.pp<(a+1)/10)] for a in range(10)] if len(z)))
print('\nCONTESTED (.92 of his arm up) tries for third, air, under two out, by place: contested of 100 tries, won of 100 [won]')
j['sh']=j.mph/j.armf; x=j[(j.kind=='s13')&(j.la>=9.5)&(j.outs<2)&(j.tried==1)&j.sh.notna()]; ap=x.p.abs()
sd=np.where(x.pos==7,np.select([x.p<-33,x.p<-21],['line','at him'],'gap'),np.where(x.pos==9,np.select([x.p>33,x.p>21],['line','at him'],'gap'),np.where(ap<8,'at him','away'))); x=x.assign(side=sd,dep=np.where(x.far<260,'under 260',np.where(x.far<300,'260-300','300 up')))
for c in ('side','dep'):
    for v in x[c].unique():
        s=[]
        for p,l in ((7,'left'),(8,'center'),(9,'right')):
            z=x[(x.pos==p)&(x[c]==v)]; k=z[z.sh>=.92]
            if len(z)>9: s.append('%s [%d] %.0f, %.0f [%d]'%(l,len(z),100*len(k)/len(z),100*k.out.mean() if len(k) else 0,k.out.sum()))
        print('  %-10s '%v+' ; '.join(s))
print('\nOURS, tries for third from left, air, under two out: outs of 100 if')
d=O[(O.kind=='s13')&(O.la>=9.5)&(O.outs<2)]; t=d[(d.pos==7)&(d.tried==1)]; lim=t[t.out==1].true.max(); print('  ours as is %.1f; share of tries with seconds to spare under a line: '%(100*t.out.mean())+' '.join('%.1f: %.1f'%(a,100*(t.true<a).mean()) for a in (0,.1,.2,.3,.4,.5,.6)))
near=t[t.true<.4]; f=lambda s:np.interp(s,[-.4,0,.1,.2,.3,.4],[*(near[near.true.between(a,b)].out.mean() if len(near[near.true.between(a,b)]) else 1 for a,b in ((-9,-.1),(-.1,.05),(.05,.15),(.15,.25),(.25,.4))),0])
a=O[(O.kind=='s13')&(O.tried==1)&(O.true<.5)]; e=np.arange(-.5,.55,.1); r=[a[(a.true>=u-.05)&(a.true<u+.05)].out.mean() for u in e]; r=np.where(np.isnan(r),1,r); F=lambda s:np.interp(s,e,r,left=1,right=0); print('  outs by true seconds to spare, every field: '+' '.join('%+.1f: %.2f'%z for z in zip(e,r)))
print('  the throw quicker by s, tries as they are: '+' '.join('%.1f: %.1f'%(c,100*F(t.true.values-c).mean()) for c in (0,.1,.2,.3,.4,.5)))
rg=np.random.default_rng(3); h=d[d.pos==7]; ask=t.est.quantile(.02)
print('  the runner surer by s (goes on that much less), tries / outs of 100: '+' '.join('%.1f: %.1f/%.1f'%(c,100*z.mean(),100*F(h.true.values[z]).mean()) for c in (0,.1,.2,.3,.4) for z in [((h.tried==1)|((h.est+c>=h.ask)&(h.est<h.ask))).values] ) if 'ask' in h else '  no ask column: '+str(list(h.columns)))
print('  had to away, s, by side and depth (ours, left): '+' ; '.join('%s %s %.2f [%d]'%(n,m,(z.ready-z.tp).median(),len(z)) for n,u,v in (('line',-60,-33),('at him',-33,-21),('gap',-21,20)) for m,a,b in (('under 260',0,260),('260-300',260,300)) for z in [h[(h.p>=u)&(h.p<v)&(h.far>=a)&(h.far<b)]]))
