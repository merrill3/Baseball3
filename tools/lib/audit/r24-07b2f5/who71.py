# 571, part 3b: whose time is it? The same low balls at the lines read by (1) other runners (is the ball in hand late for them too?), (2) outs among the batters who tried (a wrong clock, or a bolder batter?), (3) Savant's own speed of the throw, (4) how far MLB's men differ.   python3 -W ignore who71.py
from lib71 import *; import json,glob
q=get('g4x'); q=q.assign(R=np.hypot(q.x,q.yy)); LA=(('under 10',-90,10),('10 to 20',10,20)); RG=(('lines',38,90),('gaps',12,38))
print('(1) seconds missing from our defense (+: MLB\'s is slower) by each runner, asks and errors held at 570\'s, no luck; two outs for the runners')
for k,o,ask,er in (('b2',None,.121,.17),('s13',2,.45,.33),('s2h',2,-.05,.17),('d1h',2,-.05,.17),('d1h',1,.16,.5),('d1h',0,.6,.5)):
    for n,a,b in LA:
        s='  %-26s %-9s'%(NAME[k]+('' if o is None else ', %d out'%o),n)
        for y,ys in Y+(('all',A+B),):
            for r,p,pp_ in RG:
                x=q[(q.kind==k)&q.y.isin(ys)&(q.full==0)&q.la.between(a,b,inclusive='left')&q.p.abs().between(p,pp_,inclusive='left')].sort_values('id').copy()
                if o is not None: x=x[x.outs==o]
                if x.id.nunique()<30: s+=' | %s %s %d: too few'%(y,r,x.id.nunique()); continue
                x['m']=new(x); d=Data(x); t=100*d.t.mean(); lo,hi=-2.5,2.5
                for _ in range(15): c=(lo+hi)/2; lo,hi=(c,hi) if d.rate(curves(c,.001,er,ask,0,.01))[0]<t else (lo,c)
                s+=' | %s %s %d: MLB %.0f, ours %.0f, %+.2f'%(y,r,d.n,t,d.rate(curves(0,.001,er,ask,0,.01))[0],lo)
        print(s)
print('\n(2) the batter who tried, by seconds to spare on the clock (570\'s): plays, went, and outs of 100 tries; MLB | what the clock says')
for n,a,b in LA:
    for r,p,pp_ in RG:
        x=b2(q[q.la.between(a,b,inclusive='left')&q.p.abs().between(p,pp_,inclusive='left')]); s='  %-9s %-6s'%(n,r); h,sf,ou=curves(0,.001,.17,.121,0,.01); kk=np.clip(((x.m.clip(-5.9,5.9)+6)/.01).astype(int),0,1200).values
        for u,v in ((-4,-1),(-1,-.5),(-.5,0),(0,.5),(.5,1),(1,4)):
            g=(x.m.between(u,v)).values; w=x.w.values*g; T=(w*x.tried).sum(); O=(w*x.out).sum(); gt=(w*(sf+ou)[kk]).sum()
            s+=' | %+.1f to %+.1f: %.0f, went %.0f (%.0f), out %.1f (%.1f)'%(u,v,w.sum(),100*T/max(1e-9,w.sum()),100*gt/max(1e-9,w.sum()),100*O/max(T,1e-9),100*(w*ou[kk]).sum()/max(gt,1e-9))
        print(s)
T=pd.DataFrame([(r['play_id'],r['fielder_id'],r['metric']) for f in glob.glob('/root/w/arm/t/*.json') for r in json.load(open(f))],columns='play fid2 mph'.split()).dropna().drop_duplicates('play')
pp=pd.read_pickle('/root/w9/pp.pkl'); pp=pp[pp.kind=='b2'][['ab','play']].drop_duplicates('ab'); g=b2(q); g['tw']=g.t*g.w; d=g.groupby('id').agg(ab=('ab','first'),la=('la','first'),p=('p','first'),far=('far','first'),tried=('tried','first'),out=('out','first'),fid=('fid','first'),arm=('armk','first'),mm=('m',lambda m:np.average(m,weights=g.w[m.index]))).merge(pp,on='ab').merge(T,on='play',how='left'); d['got']=d.mph.notna()&(d.fid==d.fid2)&d.arm.notna(); d['sh']=d.mph/d.arm
print('\n(3) the throw: listed on, share of his arm figure 10 50 90, soft (under .75) of 100')
for n,a,b in LA:
    for r,k in (('left line',d.p<=-38),('right line',d.p>=38),('gaps',d.p.abs().between(12,38))):
        for t,c in (('went',d.tried==1),('held',d.tried==0),('went, within .5 s',(d.tried==1)&(d.mm.abs()<.5)),('held, within .5 s',(d.tried==0)&(d.mm.abs()<.5)),('ours says late by .5 up, went',(d.tried==1)&(d.mm<-.5)),('thrown out',d.out==1)):
            z=d[d.la.between(a,b,inclusive='left')&k&c]; v=z[z.got]; print('  %-9s %-10s %-30s %5d plays, listed on %3.0f | '%(n,r,t,len(z),100*z.got.mean())+(('%s | soft %.0f'%(pc(v.sh,None,(10,50,90)),100*(v.sh<.75).mean())) if len(v)>11 else 'too few'))
