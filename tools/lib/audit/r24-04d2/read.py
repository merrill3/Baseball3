# 4d2 (743): one season (ARM-SEED, or an MLB year) to its rows: {row: [value, error with a game as the unit]}, into out/NAME.json.   python3 -I -B read.py NAME
import sys,os,json; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H,'../r24-04d1')); from lib739 import *
import importlib.util
n=sys.argv[1]; src=open(os.path.join(H,'../r24-04d1/part2b.py')).read().split('for n in sys.argv')[0].split('import *',1)[1]; exec(src) # 739's prep2, par, run
if n.isdigit(): L=[onem(x) for x in sorted(glob.glob(W+'/all/%s-*.pkl'%n))]
else: s=int(n.split('-')[1]); L=[oner((s,x)) for x in sorted(glob.glob(W+'/us2/%s/pitches-*'%n))]
d=order(pd.concat([x for x in L if x is not None],ignore_index=True)); R={}
R['bip']=[float(d.bip.sum()/d.game_pk.nunique()),0]; R['games']=[int(d.game_pk.nunique()),0]
def put(k,v): R[k]=[float(v[0]),float(v[1])]
def dif(a,b): return a[0]-b[0],np.hypot(a[1],b[1])
P=pas(d); S,O=sws(d)
def res(q): # like lib739's sws, for any 0/1 column f
    lg=q.f.mean(); g=lambda k,m:(q.groupby(k).f.transform('sum')+lg*m)/(q.groupby(k).f.transform('size')+m); u=q.f-g(['batter'],100)-g(['pitcher','pitch_type'],60)+lg; return 100*(u-u.groupby([q.z,q.strikes,q.pitch_type]).transform('mean'))
x=d[d.sw].copy(); x['z']=(x.e//3).clip(-4,5); x['f']=(x.ev.eq('')&~x.whiff).astype(float); S['rf']=res(x)
Z=d[(d.strikes==0)&(d.sw|d['take'])&d.e.notna()].copy(); Z['z']=(Z.e//3).clip(-4,5); Z['f']=Z.sw.astype(float); Z['rz']=res(Z); C=Z[(Z.e>0)&(Z.e<12)]
P['k1']=100.*P.k; P['b1']=100.*P.bb; d['m1']=np.where(d.sw,100.*d.whiff,np.nan); G=d[d.sw]
sP,sS,sZ,sC=(q[q.sp&q.bf.notna()].copy() for q in (P,S,Z,C))
for q in (sP,sS,sZ,sC): q['full']=q.groupby(['game_pk','pitcher']).bf.transform('max')
full=sP.groupby(['game_pk','pitcher']).bf.max().rename('full')
for q in (sS,sZ,sC): q['full']=q[['game_pk','pitcher']].join(full,on=['game_pk','pitcher']).full
for hh,l in ((None,''),(1,' home')):
    w=lambda q:q if hh is None else q[q.h==hh]
    for lo,t in ((18,'12'),(27,'23')):
        z=w(sP); z=z[(z.full>=lo)&(z.bf<=lo)]
        for c,s,nm in (('k',100,'K'),('bb',100,'BB'),('w',1000,'wOBA')):
            T=z.pivot_table(index=['game_pk','pitcher','batter'],columns='see',values=c,aggfunc='first').astype(float); a,b=lo//9-1,lo//9; u=(s*(T[a]-T[b])).dropna(); g=(u-u.mean()).groupby(level=0).sum(); put(t+' '+nm+l,(u.mean(),(g**2).sum()**.5/len(u)))
        for nm,q,c in (('miss',sS,'rm'),('foul',sS,'rf'),('swing0',sZ,'rz'),('chase0',sC,'rz'),('contact',sP,'rc')):
            q=w(q); q=q[q.full>=lo]; put(t+' '+nm+l,dif(me(q[q.bf.between(lo-17,lo-9)],c),me(q[q.bf.between(lo-8,lo)],c)))
    q=prep2(w(d)); q=q[q.sp]; a,b=par(q[q.bf<=9]),par(q[q.bf.between(10,18)]); x=run(b); R['swap whole'+l]=[float((run(a)-x)[0]),0]
    for f_ in b: R['swap '+f_+l]=[float((run({**b,f_:a[f_]})-x)[0]),0]
# who gets first looks: raw less the league's
lg={c:P[c].mean() for c in ('k1','b1')}; lg['m1']=G.m1.mean()
for c in lg: R['all '+c]=list(map(float,me(P if c!='m1' else G,c)))
G=G.join(P.groupby(['y','pitcher']).st_sh.first(),on=['y','pitcher'])
for c,q in (('k1',P),('b1',P),('m1',G)):
    for l,y in (('look1',q[q.sp&(q.see==1)]),('look2',q[q.sp&(q.see==2)]),('look3',q[q.sp&(q.see==3)]),('starters',q[q.sp]),('relievers',q[~q.sp]),('reg look1',q[q.sp&(q.see==1)&(q.st_sh>.7)]),('reg starters',q[q.sp&(q.st_sh>.7)])): m,e=me(y,c); put('who %s %s'%(c,l),(m-lg[c],e)); R['n %s %s'%(c,l)]=[len(y),0]
    a=me(q[~q.sp],c); put('who %s rel-st'%c,dif(a,me(q[q.sp],c))); put('who %s rel-look1'%c,dif(a,me(q[q.sp&(q.see==1)],c)))
# the same pitcher in both roles (30 batters or more in each), weighted by the smaller count
g=P.groupby(['pitcher','sp']).k1.agg(['mean','size']).unstack(); g=g[(g['size'].fillna(0).min(axis=1)>=30)]
if len(g)>2: ww=g['size'].min(axis=1); u=g['mean'][False]-g['mean'][True]; m=(u*ww).sum()/ww.sum(); put('same pitcher K rel-st',(m,((ww*(u-m))**2).sum()**.5/ww.sum())); R['n same pitcher']=[len(g),0]
for a,b in BF: put('bf %d-%d'%(a,b),me(sP[sP.bf.between(a,b)],'rk')); put('bfm %d-%d'%(a,b),me(sS[sS.bf.between(a,b)],'rm'))
I=lambda a,b,c:me(P[P.inning.between(a,b)],c)
for c in ('rk','k1'): put('inn 1 '+c,dif(I(1,1,c),I(4,6,c))); put('inn 2-3 '+c,dif(I(2,3,c),I(4,6,c)))
r=P[~P.sp]; put('rel 1-3',me(r[r.bf<=3],'rk')); put('rel 1-3 less 4-9',dif(me(r[r.bf<=3],'rk'),me(r[r.bf.between(4,9)],'rk')))
json.dump(R,open(os.path.join(H,'out',n+'.json'),'w')); print(n,'balls in play a game %.1f games %d'%(R['bip'][0],R['games'][0]))
