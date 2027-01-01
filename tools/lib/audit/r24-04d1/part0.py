# 4d1 (739) part 0: the times through the order.   python3 -I part0.py joined|off|2024_2025_2026|2021_2022_2023
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib739 import *
n=sys.argv[1]; d=load(n); sys.stdout=open(OUT+'part0-%s.txt'%n,'w'); print(n,'balls in play a game',bips(d),'| games',d.game_pk.nunique())
P=pas(d); S,O=sws(d); sP,sS,sO=(q[q.sp&q.bf.notna()] for q in (P,S,O)); MS=(('strikeouts',sP,'rk'),('walks',sP,'rb'),('misses',sS,'rm'),('chases',sO,'rs'),('wOBA contact',sP,'rc'),('wOBA',sP,'rw'))
for l,sel in (('all',None),('visiting hitters',0),('home hitters',1)):
    print('A against own levels, starters, batters',BF,l)
    for m,q,c in MS: print('  %-13s'%m,' | '.join(f(x,c) for a,b in BF for x in [q[q.bf.between(a,b)&((q.h==sel) if sel is not None else True)]]))
print('B raw, per 100: k bb w(points) of batters 1-9, 10-18, 19-27 (starters):',' | '.join('%.1f %.1f %.0f'%(100*q.k.mean(),100*q.bb.mean(),1000*q.w.mean()) for a in (1,10,19) for q in [sP[sP.bf.between(a,a+8)]]))
# paired: starts past 18 batters, the same hitter off the same starter, first look less second (and second less third)
def pair(q,lo,sel=None):
    full=q.groupby(['game_pk','pitcher']).bf.transform('max'); z=q[(full>=lo)&(q.bf<=lo)]; z=z if sel is None else z[z.h==sel]; r=[]
    for c,s in (('k',100),('bb',100),('w',1000)):
        t=z.pivot_table(index=['game_pk','pitcher','batter'],columns='see',values=c,aggfunc='first').astype(float); a,b=(lo//9)-1,lo//9; u=(s*(t[a]-t[b])).dropna(); g=(u-u.mean()).groupby(level=0).sum(); r.append('%s %+.2f ±%.2f'%(c,u.mean(),(g**2).sum()**.5/len(u)))
    return ', '.join(r)
print('C paired, first look less second (starts of 18 batters or more): all',pair(sP,18),'| visiting',pair(sP,18,0),'| home',pair(sP,18,1)); print('C second less third (27 or more):',pair(sP,27))
print('C by year, k and w:',' | '.join('%s %s'%(y,pair(q,18)) for y,q in sP.groupby('y')))
# same slots as misses: paired by own-level means within start
def lk(q,c): full=q.groupby(['game_pk','pitcher']).bf.transform('max'); return q[full>=18]
for m,q,c in MS[2:5]: z=lk(q,c); a,b=me(z[z.bf<=9],c),me(z[z.bf.between(10,18)],c); print('  in those starts, first time less second, %s %+.2f ±%.2f'%(m,a[0]-b[0],np.hypot(a[1],b[1])))
# relievers' second look
r=P[~P.sp]; print('D relievers, batters 1-3 k',f(r[r.bf<=3],'rk'),'w',f(r[r.bf<=3],'rw'),'| 4-9 k',f(r[r.bf.between(4,9)],'rk'),'w',f(r[r.bf.between(4,9)],'rw'))
# the starter by pitch count, against the same start's pitches 26 to 50
T=d[d.sp]; PC=((1,5),(6,10),(11,15),(16,25),(26,50),(51,75),(76,120)); ff=T[T.pitch_type=='FF']; b=ff[ff.pn.between(26,50)].groupby(['game_pk','pitcher']).release_speed.mean().rename('b'); ff=ff.join(b,on=['game_pk','pitcher']); ff['dv']=ff.release_speed-ff.b
for l,sel in (('all',None),('visiting starters',1),('home starters',0)):
    q=ff if sel is None else ff[ff.h==sel]; print('E four-seam mph against pitches 26-50 of the start, by pitch',PC,l,':',' | '.join(f(q[q.pn.between(a,b)],'dv',2) for a,b in PC))
T=T.copy(); K=['y','pitcher','pitch_type','stand','strikes']; g=T.groupby(K); nn=g.plate_x.transform('size'); T=T[nn>=15]
for c in ('plate_x','plate_z'): g=T.groupby(K)[c]; T['d'+c]=((T[c]-g.transform('mean'))**2)*g.transform('size')/(g.transform('size')-1)
T['ow']=T.dplate_x+T.dplate_z; base=T.groupby(['y','pitcher','pitch_type']).ow.transform('mean'); T['rel']=50*np.log(1)+50*(T.ow/base-1)
for l,sel in (('all',None),('visiting starters',1),('home starters',0)):
    q=T if sel is None else T[T.h==sel]; print('F scatter of place about own mean by type, side, strikes (%, against own average):',l,' | '.join(f(q[q.pn.between(a,b)],'rel') for a,b in PC))
T=d[d.sp].copy(); T['fb']=100.*T.pitch_type.isin(['FF','SI']); T['fr']=T.fb-T.groupby(['y','pitcher','strikes','balls']).fb.transform('mean'); T['bf2']=T.bf; print('G fastball share against own by count, batters',BF,':',' | '.join(f(T[T.bf.between(a,b)],'fr') for a,b in BF))
# the spread of the gain over starters: k and misses, first time less second, by kind and split halves
def start(q,c): z=q[q.bf<=18].copy(); z['t']=(z.bf<=9); u=z.groupby(['y','pitcher','game_pk','t'])[c].agg(['sum','size']).unstack(); u=u.fillna(0); return u
kd=d[d.sp].groupby(['y','pitcher']).agg(n=('pn','size'),fbs=('pitch_type',lambda v:v.isin(['FF','SI']).mean()),top=('pitch_type',lambda v:v.value_counts(normalize=True).iloc[0]),nt=('pitch_type',lambda v:(v.value_counts(normalize=True)>.05).sum())); kd['mph']=d[d.sp&d.pitch_type.isin(['FF','SI'])].groupby(['y','pitcher']).release_speed.mean(); kd['kr']=sP.groupby(['y','pitcher']).k.mean()
kd=kd[kd.n>=600]; print('H kinds of starter (600 pitches or more: %d): first time less second, strikeouts / misses a swing'%len(kd))
def g12(q,c,ids): z=q.join(ids.rename('ok'),on=['y','pitcher'],how='inner'); a,b=me(z[z.bf<=9],c),me(z[z.bf.between(10,18)],c); return '%+.1f ±%.1f'%(a[0]-b[0],np.hypot(a[1],b[1]))
for c in ('fbs','top','nt','mph','kr'):
    cut=[-np.inf,3.5,4.5,np.inf] if c=='nt' else [-np.inf,*kd[c].quantile([1/3,2/3]),np.inf]; B=pd.cut(kd[c],cut,labels=['low','mid','high']); print('  %-4s'%c,' | '.join('%s (%.2f) %s / %s'%(l,kd[c][B==l].mean(),g12(sP,'rk',kd[c][B==l]),g12(sS,'rm',kd[c][B==l])) for l in ('low','mid','high')))
for m,q,c in (('strikeouts',sP,'rk'),('misses',sS,'rm')):
    u=start(q,c); v=[]
    for h in (0,1):
        x=u[u.index.get_level_values('game_pk')%2==h].groupby(level=[0,1]).sum(); v.append((x['sum'][True]/x['size'][True]-x['sum'][False]/x['size'][False]).rename(h)); v[-1]=v[-1][(x['size'].min(axis=1)>=40)]
    j=pd.concat(v,axis=1).dropna(); j=j[j.index.isin(kd.index)]; cv=j.cov().iloc[0,1]; print('I %s: the gain between starters, halves of starts: %d, SD of a half %.1f, correlation %+.2f, true spread %s'%(m,len(j),j.std().mean(),j.corr().iloc[0,1],'%.1f'%cv**.5 if cv>0 else 'none shown (covariance %.1f)'%cv))
