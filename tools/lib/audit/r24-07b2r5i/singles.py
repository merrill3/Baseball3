# 7b2r5i: where a8's extra singles over g8 sit. The clock acts on a runner on third (or second) when a fly is caught; it can reach a single only through who is on base and how the infield stands.   python3 -W ignore singles.py > out/singles.txt
import pandas as pd,numpy as np,glob
S=(104,105,106,107); R={}
for D,A in (('/root/w/r81','a8'),('/root/w/r81','g8'),('/root/w/r78','a7'),('/root/w/r75','g4'),('/root/w/r75','a5')):
    for s in S:
        d=pd.concat([pd.read_csv(f,sep='\t',usecols=['game_pk','events','on_1b','on_2b','on_3b','outs_when_up'],low_memory=False) for f in glob.glob('%s/%s-%d/*.tsv.gz'%(D,A,s))]); d=d[d.events.notna()&(d.events!='')]; n=2*d.game_pk.nunique(); t=d.on_3b.notna(); e=d.on_1b.isna()&d.on_2b.isna()&~t; y=d.events=='single'
        R[(A,s)]=dict(singles=y.sum()/n,empty=(y&e).sum()/n,third=(y&t).sum()/n,other=(y&~t&~e).sum()/n,pa=len(d)/n,pa_empty=e.sum()/n,pa_third=t.sum()/n,rate_empty=100*(y&e).sum()/e.sum(),rate_third=100*(y&t).sum()/t.sum(),rate_other=100*(y&~t&~e).sum()/(~t&~e).sum(),n=n)
r=pd.DataFrame(R).T
for a,b in (('a8','g8'),('a7','g4'),('a5','g4')):
    z=r.loc[a]-r.loc[b]; print('%s less %s, singles a team-game by season: %s | '%(a,b,' '.join('%+.3f'%x for x in z.singles))+', '.join('%s %+.3f (%.3f)'%(c,z[c].mean(),z[c].std()/2) for c in z if c!='n'))
n=r.loc['a8'].n.sum(); m=r.loc['g8'].singles.mean(); pa=r.loc['g8'].pa.mean(); c=np.sqrt(2*m*(1-m/pa)/n); print('error by counting alone, four seasons against four: %.3f; six against six %.3f'%(c,c*np.sqrt(4/6)))
z=np.r_[(r.loc['a8']-r.loc['g8']).singles.values,(r.loc['a7']-r.loc['g4']).singles.values]; print('the second try on both bats, eight pairs: %+.3f (%.3f)'%(z.mean(),z.std(ddof=1)/8**.5))
