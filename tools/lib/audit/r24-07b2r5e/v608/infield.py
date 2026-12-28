# 608: a runner on third under two out, the ball caught by an infielder: how often he goes, MLB's and ours.   SEEDS=.. python3 -W ignore infield.py DIR > out/infield.txt
import sys,os; D=sys.argv[1]; sys.argv=sys.argv[:1]; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../../r24-07b2r',H+'/../../r24-07b2r5f']
from both import *; import both
S=[int(x) for x in os.environ['SEEDS'].split(',')]
R=pd.read_pickle('/root/w9/m.pkl'); print('MLB events, caught or not, third occupied, under two out, infielder:',dict(R[(R.frm==3)&(R.outs<2)&(R.pos<7)&R.y.isin([2024,2025,2026])&(R.la>=10)].events.value_counts()))
b=R[R.y.isin([2024,2025,2026])&(R.home_team!='COL')&(R.end>=0)&~R.bunt&~R.err&~R.dgr&R.la.notna()&(R.frm==3)&(R.outs<2)]; DE=b.des.fillna('').str.lower(); air=DE.str.contains('flies|pops|lines|sacrifice fly')&~DE.str.contains('ground'); b=b.assign(air=air)
m=b[(b.pos<7)&b.air&b.events.isin(['field_out','sac_fly','sac_fly_double_play','double_play'])].copy(); m['far']=np.hypot(m.hc_x-126,205-m.hc_y)*2.375
g=2*pd.read_pickle('/root/w9/m.pkl').query('y>=2024').game_pk.nunique()
def rep(n,d,went,outs,tg):
    print('%s: %d catches with a runner on third, he went on %d (%.1f of 100), %d of them out; %.4f goes a team-game, %.0f a league season (4,860)'%(n,len(d),went.sum(),100*went.mean(),(went&outs).sum(),went.sum()/tg,4860*went.sum()/tg))
    for a,z in ((0,100),(100,140),(140,180),(180,220),(220,400)): k=(d.far>=a)&(d.far<z); print('    %3d to %3d ft: %5d, went %d (%.1f)'%(a,z,k.sum(),went[k].sum(),100*went[k].mean() if k.sum() else 0))
    k=(d['diff']<=-3)&(d.inn>=4); print('    behind by 3+ from the 4th: %d, went %d; other scores: %d, went %d'%(k.sum(),went[k].sum(),(~k).sum(),went[~k].sum()))
m['inn']=m.inning; went=(m.end==4)|((m.end==0)&(m.events!='double_play')); rep('MLB 2024 to 2026',m,went,m.end==0,g)
print('    out on it (doubled off third or thrown out at home), all: %d; by event: %s'%((m.end==0).sum(),dict(m[m.end==0].events.value_counts()))); 
for x in m[went].des.head(12): print('     ',str(x)[:170])
for a in ('a8','h8'):
    d=runs(a,S,D); d=d[(d.err==0)&~d.park.isin(OUT)&(d.kind==1)&(d.frm==3)&(d.pos<7)].copy(); d['far']=d.dist; w=(d.end>=4)|(d.end==0); rep('ours '+a,d,w,d.end==0,both_g) if 0 else rep('ours '+a,d,w,d.end==0,4860*len(S))
