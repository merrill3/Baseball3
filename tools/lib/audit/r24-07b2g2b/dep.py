# 7b2g2b 4b: speed kept by what made the swing's most: the bat, the swing against the hitter's own usual, the hitter's own bat, the pitch; even games.   PLACE=1 python3 -W ignore dep.py NAME ..
import sys,os; HB_=os.path.dirname(os.path.abspath(__file__)); ARG_=list(sys.argv); s_=open(HB_+'/fit2.py').read().split("if __name__=='__main__'")[0].replace('ARG_=list(sys.argv); ',''); exec(compile(s_,HB_+'/fit2.py','exec'))
A_=d.copy(); A_=A_[A_.bat_speed>=50]; own=A_.groupby('batter').bat_speed.agg(['mean','size']); d['own']=d.batter.map(own['mean'].where(own['size']>=100))
def tab(n,x):
    b=x['bat']; x=x[x.own.notna()]; b=x['bat']; print('\n'+n,'corr with kept: bat %.3f, own bat %.3f, bat less own %.3f, pitch %.3f; of the most: '%tuple(np.corrcoef(v,x.kp)[0,1] for v in (b,x.own,b-x.own,x.v)))
    for l,v,e in (('bat',b,[50,60,65,68,70,72,74,76,78,81,95]),('less own',b-x.own,[-30,-8,-5,-3,-1,0,1,3,5,8,20]),('own',x.own,[60,67,69,70,71,72,73,74,76,80]),('pitch',x.v,[68,76,80,83,86,89,92,94,96,98,103])): print('  %-9s'%l,e,'\n     50',T([x.kp[(v>=s)&(v<t)].median() if ((v>=s)&(v<t)).sum()>100 else np.nan for s,t in zip(e,e[1:])],'%.3f'),'\n     90',T([x.kp[(v>=s)&(v<t)].quantile(.9) if ((v>=s)&(v<t)).sum()>100 else np.nan for s,t in zip(e,e[1:])],'%.3f'),'\n     share',T([100*((v>=s)&(v<t)).mean() for s,t in zip(e,e[1:])],'%.0f'))
m=fair(d); tab('MLB',m)
for nm in ARG_[1:]:
    p=json.load(open(HB_+'/out/fit-%s.json'%nm)); e=bench(p,'r'); e['own']=d.own.values; e['own']=e.batter.map(e[e.bat>=50].groupby('batter').bat.mean()).where(d.own.notna().values) if 'batter' in e else e.own; tab(nm,fair(e))
