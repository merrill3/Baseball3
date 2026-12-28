# 7b2r2 (550): what moved beside the runners, and why. Steals: tries for each 1,000 pitches with that man free to go (first, second empty; second, third empty), so that more chances and a bolder runner come apart. Ground balls under two out: which out the defense takes, by who is on first and second.   python3 -W ignore why50.py DIR "SEEDS" ARM ..
import sys,os,json,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2r'); import pandas as pd,numpy as np,dp49; from multiprocessing import Pool
D=sys.argv[1]; S=[int(s) for s in sys.argv[2].split()]; A=sys.argv[3:]
def one(j):
    a,s=j; ps=sorted(glob.glob('/root/b3-audit/ruled/pitches-%d-*'%s if a=='MLB' else '%s/%s-%d/pitches-*'%(D,a,s))); d=dp49.load(ps); o1,o2,o3=d.on_1b.notna(),d.on_2b.notna(),d.on_3b.notna(); g=2*d.game_pk.nunique(); ch=np.array([(o1&~o2).sum(),(o2&~o3).sum()]); two=(o1&o2&~o3).sum()
    t=np.zeros(2) if a=='MLB' else np.array(json.load(open('%s/%s-%d.steal'%(D,a,s)))['tries'][1:3]); e=dp49.frame(d); e['la']=pd.to_numeric(e.launch_angle,errors='coerce'); e=e[(e.la<10)&(e.outs_when_up<2)&e.on_1b.notna()&(pd.to_numeric(e.bunt,errors='coerce')!=1)]; r={}
    for n,q in (('first only',e[e.on_2b.isna()&e.on_3b.isna()]),('first and second',e[e.on_2b.notna()&e.on_3b.isna()])):
        dp=q.events.isin(['grounded_into_double_play','double_play','triple_play']); f=q.events.isin(['force_out','fielders_choice_out','fielders_choice']); third=f&q.same&q.n3.isna()&q.n2.eq(q.on_1b); r[n]=(len(q),dp.sum(),(f&~third).sum(),third.sum(),q.events.eq('field_out').sum())
    return a,g,ch,t,r,two
if __name__=='__main__':
    with Pool(3) as P: W=P.map(one,[('MLB',y) for y in (2024,2025,2026)]+[(a,s) for a in A for s in S])
    for a in ['MLB']+A:
        w=[x for x in W if x[0]==a]; g=sum(x[1] for x in w); ch=sum(x[2] for x in w); t=sum(x[3] for x in w)
        if a!='MLB': print('%-6s chances to steal second, third, pitches a team-game: %.2f %.2f | tries %d %d | tries of 1,000 chances: %.2f (%.2f) %.2f (%.2f)'%(a,*(ch/g),*t,1e3*t[0]/ch[0],1e3*t[0]**.5/ch[0],1e3*t[1]/ch[1],1e3*t[1]**.5/ch[1]))
        for n in ('first only','first and second'):
            z=np.array([x[4][n] for x in w]).sum(0); print('   %-6s grounders with a man on %s: %.3f a team-game | of 100: double play %.1f | one out at second%s %.1f | one out at third %.1f | only the batter %.1f'%(a,n,z[0]/g,100*z[1]/z[0],'' if n=='first only' else ' (or home)',100*z[2]/z[0],100*z[3]/z[0],100*z[4]/z[0]))
