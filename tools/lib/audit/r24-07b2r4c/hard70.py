# 7b2r4c (570d): how hard outfielders throw home against to third, of the thrower's arm-strength figure. Savant's list of throws gives no base: it is taken as the only base a lone runner could be thrown out at (flies: a runner on third alone, on second alone; singles: on second alone, on first alone), tries within .75 s on the game's clock, or outs. 2024-26.   python3 -W ignore hard70.py
from ex70 import *; import json,glob
T=pd.DataFrame([(r['play_id'],r['fielder_id'],r['metric']) for f in glob.glob('/root/w/arm/t/*.json') for r in json.load(open(f))],columns='play fid2 mph'.split()).dropna().drop_duplicates('play')
pp=pd.read_pickle('/root/w9/pp.pkl')[['ab','kind','run','play']].drop_duplicates(['ab','kind','run']); q=QF[QF.kind.isin(KS)]; q=q[(q.kind.str[0]!='f')|(q.la<=50)].copy(); q['mm']=np.asarray(spare(q,P0)); q['a_']=q.w*q.D; q['b_']=q.w*q.mm
g=q.groupby(['ab','kind','run']).agg(D=('a_','sum'),mm=('b_','sum'),occ=('occ','first'),tried=('tried','first'),out=('out','first'),y=('y','first'),fid=('fid','first'),arm=('armk','first')).reset_index(); J=g.merge(pp,on=['ab','kind','run']).merge(T,on='play',how='left'); J=J[J.arm.notna()]; J['sh']=J.mph/J.arm; J['lone']=J.occ==J.kind.map(dict(f3h=4,f2t=2,s2h=2,s13=1)); J['got']=J.mph.notna()&(J.fid==J.fid2)
def r(x): return '%4d %s'%(len(x),pc(x.sh,None,(10,50,90))) if len(x)>=12 else '%4d too few'%len(x)
for t,a,b in (('a fly','f3h','f2t'),('a single','s2h','s13')):
    print(t)
    for n,c in (('lone runner, tried, close',J.lone&(J.tried==1)&(J.mm.abs()<.75)),('lone runner, tried, any',J.lone&(J.tried==1)),('any runners, tried, close',(J.tried==1)&(J.mm.abs()<.75)),('thrown out',J.out==1)):
        L=[]
        for l,lo,hi in (('all',0,999),('under 230 ft',0,230),('230 to 270',230,270),('270 up',270,999)):
            h,d=[J[c&J.got&(J.kind==k)&J.D.between(lo,hi,inclusive='left')] for k in (a,b)]; e=np.sqrt(sum(z.sh.var()/max(1,len(z)) for z in (h,d))) if min(len(h),len(d))>11 else np.nan; L.append('%s: home %s, third %s, mean home less third %+.3f (%.3f)'%(l,r(h),r(d),h.sh.mean()-d.sh.mean(),e))
        print('  %-27s listed on %.0f, %.0f of 100 | '%(n,*[100*J[c&(J.kind==k)].got.mean() for k in (a,b)])+' | '.join(L))
    print('\nsoft throws (under .75 of his figure), of 100, runner tried, by seconds to spare on the game\'s clock:')
    for k in ('f3h','s2h','s13'):
        x=J[J.got&J.lone&(J.tried==1)&(J.kind==k)]; print('  %-26s'%NAME[k]+' | '.join('%+.1f to %+.1f: %.0f of 100 (%d throws)'%(a,b,100*(z.sh<.75).mean(),len(z)) for a,b in ((-2,-.2),(-.2,.2),(.2,.6),(.6,1.),(1.,3.)) for z in [x[x.mm.between(a,b)]] if len(z)>11))
