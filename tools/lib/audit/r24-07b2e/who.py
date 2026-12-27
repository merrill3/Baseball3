# Part 1.15: does the refitted rule hold within hitters, for each hand, and for hitters with few balls? MLB's hard flies (98 up, 20 to 40), all three years; seen less told, of 100 (error by the row).   python3 who.py NAME ..   (rule-NAME.json)
import os,sys; names=sys.argv[1:]; sys.argv=['rule.py','x','mapev,tilt']; exec(open('rule.py').read().split("if __name__")[0])
q=m.copy(); d=data(q); h=(q.la.between(20,40)&(q.ev>=98)).values; n=q.groupby('batter').ev.transform('size').values
def told(X,K):
    mu,s,w=law(X,d); k=np.asarray(front(X,K,d)); s2=J.exp(X['s2']); F=lambda e:np.asarray((1-w)*norm.cdf((back(X,d,0*mu+e)[0]-mu)/s)+w*norm.cdf((e-X['m2'])/s2)); a,b,c=F(-45),F(-30),F(44.999); return (b-a)*k,(c-a)*k
f=q.fair.values; p=np.nan_to_num(q.p.values); z=q.assign(T=np.asarray(d['T'])); ht=z.groupby('batter')['T'].transform('mean').values; hv=z.groupby('batter').ev.transform('mean').values; dT=z['T'].values-ht
for nm in names:
    R=json.load(open('/root/w/rule-%s.json'%nm)); num,den=told({**map7.P0,**R['X']},J.array(R['K']))
    def row(t,i): i=i&h; g=i&f; s=100*(p[g]<-30).mean(); print('  %-52s seen %4.1f told %4.1f gap %+.1f (error %.1f, n %d)'%(t,s,100*num[i].sum()/den[i].sum(),s-100*num[i].sum()/den[i].sum(),100*np.sqrt(s/100*(1-s/100)/g.sum()),g.sum()))
    print(nm); row('all',h); row('right-handed',q.R.values); row('left-handed',~q.R.values); row('hitters under 100 balls touched',n<100); row('100 to 400',(n>=100)&(n<400)); row('regulars, 1,000 up',n>=1000)
    for t,v in (("the same hitter's flatter swings (lowest third)",dT<np.quantile(dT[h],.33)),("... his steeper ones (highest third)",dT>np.quantile(dT[h],.67)),('flat hitters (lowest third)',ht<np.quantile(ht[h],.33)),('steep hitters',ht>np.quantile(ht[h],.67)),("his harder balls (over his mean by 12 mph)",q.ev.values-hv>12+np.median(q.ev.values[h]-hv[h])-12),("... his softer hard ones",q.ev.values-hv<=np.median(q.ev.values[h]-hv[h]))): row(t,v)
