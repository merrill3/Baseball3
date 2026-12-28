# 7b2g1l, question 14's facts: the bat's scatter about its line at a place (each kind its own line: place, its turn's extra by side, height and speed, side, side squared, height, speed; each pair its own middle), MLB and m9; and the pairs' offsets with more and more held.   python3 -W ignore q14.py [2026]
import sys,os,copy
src=open('size.py').read().split("out={}")[0].replace("os.path.abspath(__file__)","'%s/x'"%os.getcwd()); exec(src)
Y=(2026,) if '2026' in sys.argv else (2024,2025); d=swings(None,Y); d=d[(d.bat_speed>=50)&d.front.notna()&d.ad.notna()].reset_index(drop=True); d['pr']=((~d.R.astype(bool))*2+(~d.same.astype(bool))*1).astype(int); d['cell']=(d.k*4+d.pr).astype(int); L=pd.read_pickle('/root/w/lead.pkl'); K=['game_pk','at_bat_number','pitch_number']
write(d); MEAS.clear(); MEAS.update(json.load(open(HERE+'/out/meas-m9.json'))); p8=json.load(open('out/door-m8.json')); S=setup(p8); E=[told(d,run({**S,'seed':s},'qf')) for s in (1,2)]
def X_(D,f): return np.column_stack([f,f*D.ins,f*(D.z-2.4),D.ins,D.z-2.4,D.ins**2,f*(D.v-D.v.mean()),D.v-D.v.mean()]).astype(float)
def left(x,k,h=None):   # residual about the kind's line, each pair's own middle (or each hitter's own, h)
    m=((d.k==k)&(x.c>0)&x.ad.between(-60,60)&x.front.between(0,60)&d.ins.between(-1.5,1.5)).values; D=d[m]; f=x.front.values[m]-28.8; G=[D.pr.values]+([pd.factorize(h[m])[0]] if h is not None else []); A=dm(np.column_stack([X_(D,f),x.ad.values[m]]),G); b=np.linalg.lstsq(A[:,:-1],A[:,-1],rcond=None)[0]; r=pd.Series(np.nan,index=d.index); r[m]=A[:,-1]-A[:,:-1]@b; return r.values
q=lambda v:np.nanquantile(v,[.1,.5,.9]) if (~np.isnan(v)).sum()>150 else np.full(3,np.nan); sd=lambda v:np.nanstd(v) if (~np.isnan(v)).sum()>150 else np.nan
RM=np.full(len(d),np.nan); RO=[np.full(len(d),np.nan) for _ in E]
for k in range(6):
    r=left(d,k); RM=np.where(np.isnan(r),RM,r)
    for j,e in enumerate(E): r=left(e,k); RO[j]=np.where(np.isnan(r),RO[j],r)
def row(l,m,mo=None): mo=mo or [m]*len(E); a=RM[m]; o=[r[y] for r,y in zip(RO,mo)]; print('  %-24s n %6d | MLB %5.2f  %s | ours %5.2f  %s'%(l,(~np.isnan(a)).sum(),sd(a),T(q(a),'%+5.1f'),np.mean([sd(x) for x in o]),T(np.mean([q(x) for x in o],0),'%+5.1f')))
print('##',Y,'the scatter about the line, degrees: spread (standard deviation), then 10 50 90 of 100')
sw=lambda x,c:x[c]
BS={'50 to 60':(50,60),'60 to 66':(60,66),'66 to 72':(66,72),'72 to 78':(72,78),'78 up':(78,199)}; PB=((0,20),(20,26),(26,32),(32,38),(38,44),(44,60))
for n,ks in (('four-seam',(0,)),('sinker',(1,)),('cutter',(2,)),('slider',(3,)),('curve',(4,)),('changeup',(5,)),('sliders and curves',(3,4)),('fastballs',(0,1))):
    g=d.k.isin(ks).values; print(n); row('all',g)
    if n in('sliders and curves','fastballs'):
        for p in range(4): row(PR[p],g&(d.pr==p).values)
        for a,b in PB: row('met %d to %d in'%(a,b),g&d.front.between(a,b,inclusive='left').values,[g&e.front.between(a,b,inclusive='left').values for e in E])
        for a,b in PB[:2]: row('  the same, 60 mph up',g&d.front.between(a,b,inclusive='left').values&(d.bat_speed>=60).values,[g&e.front.between(a,b,inclusive='left').values&(e.bat>=60).values for e in E])
        for s in range(3): row('%d strikes'%s,g&(d.strikes==s).values)
        for l,(a,b) in BS.items(): row('swing '+l,g&d.bat_speed.between(a,b,inclusive='left').values,[g&e.bat.between(a,b,inclusive='left').values for e in E])
        for l,c in (('fouls',1),('fair',2)): row(l,g&(d.c==c).values,[g&(e.c==c).values for e in E])
        for l,m in (('low (under 2 ft)',d.z<2),('mid',d.z.between(2,3)),('high (over 3 ft)',d.z>3)): row(l,g&m.values)
# between hitters and inside one: an additive split by hitter (corrected for the middles taken out), each kind's line fitted with the hitter held
def split(x,h,ks,m0=None):
    n=0; ss=0; db=[]; G=0; r=np.full(len(d),np.nan)
    for k in ks: y=left(x,k,h); r=np.where(np.isnan(y),r,y)
    ok=~np.isnan(r)&(m0 if m0 is not None else True); g=len(set(zip(h[ok],d.k.values[ok],d.pr.values[ok]))) if len(ks)>1 else len(set(zip(h[ok],d.pr.values[ok]))); return np.sqrt((r[ok]**2).sum()/(ok.sum()-g)),r
def tot(R,ks,m0=None): m=d.k.isin(ks).values&(m0 if m0 is not None else True); return np.nanstd(R[m])
H9=[e.hid.astype(int).values for e in E]
print('## inside one hitter (own middle by kind held, corrected for it) and between hitters (what is left of the whole): whole, inside, between: MLB | ours')
for k in range(6): a=tot(RM,(k,)),split(d,d.batter.values,(k,))[0]; o=np.mean([(tot(r,(k,)),split(e,h,(k,))[0]) for r,e,h in zip(RO,E,H9)],0); f=lambda t:'%.2f %.2f %.2f'%(t[0],t[1],np.sqrt(max(0,t[0]**2-t[1]**2))); print('  %-10s %s | %s'%(KD[k],f(a),f(o)))
print('## inside one hitter, sliders and curves, by where met (spread MLB | ours)')
rm=split(d,d.batter.values,(3,4))[1]; ro=[split(e,h,(3,4))[1] for e,h in zip(E,H9)]
print('  '+' | '.join('%d-%d in %.2f, %.2f'%(a,b,np.nanstd(rm[d.front.between(a,b,inclusive='left').values]),np.mean([np.nanstd(r[e.front.between(a,b,inclusive='left').values]) for r,e in zip(ro,E)])) for a,b in PB),'(not corrected for the middles)')
# the hitter's own middle: does it hold from kind to kind and between halves; how wide, by side of the plate
def mids(R,h,ks,least): m=d.k.isin(ks).values&~np.isnan(R); t=pd.DataFrame(dict(h=h[m],s=d.R.values[m],r=R[m])).groupby(['h','s']).r.agg(['mean','size','var']); return t[t['size']>=least]
A,B=mids(RM,d.batter.values,(0,1),200),mids(RM,d.batter.values,(3,4),100); j=A.join(B,lsuffix='f',rsuffix='b',how='inner'); tv=lambda t:np.sqrt(max(0,t['mean'].var()-(t['var']/t['size']).mean()))
print('## each hitter\'s own middle about the line, degrees: MLB hitters\' true spread, fastballs %.2f, sliders and curves %.2f (%d, %d hitters); the two agree r %.2f; the breaking-ball middle moves %.2f a degree of the fastball one'%(tv(A),tv(B),len(A),len(B),np.corrcoef(j.meanf,j.meanb)[0,1],np.polyfit(j.meanf,j.meanb,1)[0]))
o=[(tv(mids(r,h,(0,1),200)),tv(mids(r,h,(3,4),100))) for r,h in zip(RO,H9)]; print('   ours: fastballs %.2f, sliders and curves %.2f'%tuple(np.mean(o,0)))
B=mids(RM,d.batter.values,(3,4),100); print('   MLB sliders and curves, hitters at 10 50 90 of 100:',T(B['mean'].quantile([.1,.5,.9]).values,'%+.1f'))
if Y[0]==2024:
    print('## what ours is made of: the same spread with one part taken out (sliders; curves)')
    for l,ch in (('as built',{}),('no draw of direction (3.1 degrees)',{'dsd':1e-6}),('no camera error (3.8 degrees)',{'camD':0}),('no stance (3.1 in, in the reading of the place)',{'stand':0}),('no lean by hitter (1.2 a ms)',{'lean':0}),('none of the four',{'dsd':1e-6,'camD':0,'stand':0,'lean':0})):
        s=setup({**p8,**{k:v for k,v in ch.items()}}); e=told(d,run({**s,'seed':1},'qp')); print('  %-50s %.2f ; %.2f'%(l,sd(left(e,3)),sd(left(e,4))))
print('## pairs\' offsets, direction less left v right, degrees (error by people): RvR RvL LvL | ours')
d2=d.merge(L[K+['vaa','brk']].drop_duplicates(K) if set(K)<=set(L) and 'brk' in L else L[K+['vaa']].drop_duplicates(K),on=K,how='left',suffixes=('','_l')); assert len(d2)==len(d); d2.index=d.index
def off(x,k,extra,lim=None):
    m=((d.k==k)&(x.c>0)&x.ad.between(-60,60)&x.front.between(0,60)&d.ins.between(-1.5,1.5)).values.copy()
    if lim is not None: m&=lim
    for c in extra: m&=d2[c].notna().values
    D=d[m]; X=np.column_stack([X_(D,x.front.values[m]-28.8)]+[d2.loc[m,c].values for c in extra]+[D.pr==0,D.pr==1,D.pr==2,np.ones(len(D))]).astype(float); J=np.linalg.pinv(X.T@X); b=J@(X.T@x.ad.values[m]); e=x.ad.values[m]-X@b; V=0
    for g in (pd.factorize(D.pitcher)[0],pd.factorize(D.batter)[0]): U=np.zeros((g.max()+1,X.shape[1])); np.add.at(U,g,X*e[:,None]); V=V+J@(U.T@U)@J
    return b[-4:-1],np.sqrt(np.diag(V))[-4:-1]
d2['towh']=np.where(d.R,-1,1)*d.pfx_x*12; d2['rise']=d.pfx_z*12; d2['relh']=np.where(d.R,-1,1)*d.release_pos_x; d2['bs']=d.bat_speed; d2['st']=d.strikes; sb=d.groupby('batter').R.nunique(); swh=d.batter.isin(sb[sb>1].index).values
for k in range(6):
    for l,ex,lim in (('place, side, height, speed',[],None),('and rise, break toward the hitter',['rise','towh'],None),('and bat speed, strikes',['rise','towh','bs','st'],None),('fair balls',[],(d.c==2).values),('swings 60 mph up',[],(d.bat_speed>=60).values),('not switch hitters',[],~swh)):
        a,e=off(d,k,ex,lim); t=''
        if not ex and lim is None: t=' | ours '+T(np.mean([off(x,k,ex)[0] for x in E],0),'%+.1f')
        elif ex==['rise','towh']: t=' | ours '+T(np.mean([off(x,k,ex)[0] for x in E],0),'%+.1f')
        print('  %-9s %-36s %s (%s)%s'%(KD[k],l,T(a,'%+.1f'),T(e,'%.1f'),t))
n=[(PR[p],KD[k],int(((d.k==k)&(d.pr==p)&(d.c>0)).sum())) for k in (4,5) for p in range(4)]; print('  touched balls:',' '.join('%s %s %d'%x for x in n))
