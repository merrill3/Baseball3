import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v752/turn'); from steps import *
m=mlb(); o=ours(); SI,HT=thirds(m); M=cuts(prep(m),SI,HT); U=cuts(prep(o),SI,HT)
def fe(q,y,cell,isM,lim=6):
    i=(q.d.abs()<=lim).values; q=q[i]; y=np.asarray(y,float)[i]; c=pd.factorize(cell[i])[0]
    def one(d,y,c,who=None):
        n=np.bincount(c); dm=d-(np.bincount(c,d)/n)[c]; ym=y-(np.bincount(c,y)/n)[c]; sxx=(dm*dm).sum(); b=(dm*ym).sum()/sxx
        if who is None: return b,None
        e=ym-b*dm; s=np.bincount(pd.factorize(who)[0],dm*e); return b,np.sqrt((s*s).sum())/sxx
    if isM: return one(q.d.values,y,c,q.who.values)
    b=one(q.d.values,y,c)[0]; Y=[one(q.d.values[(q.y==s).values],y[(q.y==s).values],pd.factorize(c[(q.y==s).values])[0])[0] for s in sorted(q.y.unique())]; return b,np.std(Y,ddof=1)/np.sqrt(len(Y))
grid=lambda q:(q.v*1e8+np.clip(np.floor(q.ins/0.25),-8,8)*1e6+np.clip(np.floor(q.z/0.25),0,20)*1e4+q.balls*10+q.st).values
coarse=lambda q:(q.v*1e5+q.sd*1e4+q.ht*1e3+q.balls*10+q.st).values
print('slope of each share per mph (|d|<=6): raw | held thirds+count | held 3-inch location grid+count')
for k,kn in enumerate(('fast','break','off')):
    for n,q,isM in (('MLB',M,True),('ours',U,False)):
        x=q[q.kind==k].reset_index(drop=True); print('  %-5s %-5s'%(kn,n),' | '.join('%s %+.2f / %+.2f / %+.2f(%.2f)'%(r,fe(x,100.*(x.res==j).values,np.zeros(len(x)),isM)[0],fe(x,100.*(x.res==j).values,coarse(x),isM)[0],*fe(x,100.*(x.res==j).values,grid(x),isM)) for j,r in enumerate(('miss','foul','fair'))))
# how bat speed varies with location: d by distance outside the zone (feet from the zone edge, rough: max(|ins|-.83, 1.5-z, z-3.5, 0))
for n,q in (('MLB',M),('ours',U)):
    e=np.maximum.reduce([q.ins.abs().values-.83,1.5-q.z.values,q.z.values-3.5]); print(n,'mean d by feet outside the zone (<-.4, -.4..-.2, -.2..0, 0..2, .2...4, .4...7, .7+):',fmt([q.d.values[(e>=a)&(e<b)].mean() for a,b in ((-9,-.4),(-.4,-.2),(-.2,0),(0,.2),(.2,.4),(.4,.7),(.7,9))],'%+5.2f'),'| miss share',fmt([100*(q.res.values[(e>=a)&(e<b)]==0).mean() for a,b in ((-9,-.4),(-.4,-.2),(-.2,0),(0,.2),(.2,.4),(.4,.7),(.7,9))]),'| share of swings',fmt([100*((e>=a)&(e<b)).mean() for a,b in ((-9,-.4),(-.4,-.2),(-.2,0),(0,.2),(.2,.4),(.4,.7),(.7,9))],'%4.1f'))
    for nm,i in (('high (z>3.5)',q.z.values>3.5),('low (z<1.5)',q.z.values<1.5),('outside (ins<-.83)',q.ins.values<-.83),('inside (ins>.83)',q.ins.values>.83)): print('     %-20s d %+.2f  miss %.1f  share %.1f'%(nm,q.d.values[i].mean(),100*(q.res.values[i]==0).mean(),100*i.mean()))
