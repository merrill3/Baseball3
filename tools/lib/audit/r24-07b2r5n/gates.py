# 7b2r5n: every gated row, eight seasons, with its room in errors (error: the larger of the seasons' scatter and counting's) and in the errors a six-season verdict would have.   python3 -W ignore gates.py > out/gates.txt
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); D='/root/w/r88'; os.environ['DIR']=D; S=[104,105,106,107,112,113,114,115]
sys.argv=sys.argv[:1]; sys.path[:0]=[H+'/../r24-07b2r',H+'/../r24-07b2r5']
import sea75,both; import numpy as np,pandas as pd,glob
from multiprocessing import Pool
u=lambda f:lambda d:(d.outs<2)&f(d); ot=lambda o:lambda d:d.outs==o; fl=lambda p:lambda d:d.pos==p; f0=lambda p:lambda d:(d.outs==0)&(d.pos==p)
air=lambda d:d.la>=10; gr=lambda d:d.la<10
R=[('A1 home, none out','f3h',ot(0),79.3,5,0),('A1 one out','f3h',ot(1),83.5,5,0),('A2 left','f3h',fl(7),79.6,6,0),('A2 center','f3h',fl(8),88.3,6,0),('A2 right','f3h',fl(9),77.4,6,0),('A3 outs of tries','f3h',None,2.3,2,1),('A4 third, none out','f2t',ot(0),39.2,5,0),('A5 left','f2t',f0(7),13.7,6,0),('A5 center','f2t',f0(8),45.9,6,0),('A5 right','f2t',f0(9),53.4,6,0),
 ('B1 left','s13',fl(7),16.5,6,0),('B1 center','s13',fl(8),37.3,6,0),('B1 right','s13',fl(9),44.7,6,0),('B2 in the air','s13',u(air),26.8,5,0),('B2 on the ground','s13',u(gr),32.5,5,0),('B3 none out','s2h',ot(0),47.5,6,0),('B3 one out','s2h',ot(1),60.7,6,0),('B3 two out','s2h',ot(2),93.2,6,0),('B4 first to third','s13',None,33.8,5,0),('B4 second to home','s2h',None,70.5,5,0),('B5 first to third','s13',None,2.0,2,1),('B5 second to home','s2h',None,3.1,2,1),('B6 first to home, double','d1h',None,7.1,3,1),
 ('- B5, first to third, u2','s13',lambda d:d.outs<2,None,0,1),('- B5, first to third, two out','s13',ot(2),None,0,1),('- B4, first to third, two out','s13',ot(2),None,0,0)]
def t(d,k,f,o): d=d[d.kind==k]; d=d if f is None else d[f(d)]; return 100*(d.out.sum()/max(1,d.tried.sum()) if o else d.tried.mean()),(d.tried.sum() if o else len(d))
if __name__=='__main__':
    M=both.mlb(); X={a:both.ours(a,S,D) for a in ('hb12','hb10')}; o={}
    for a,d in X.items():
        for n,k,f,m,w,out in R: v=np.array([t(d[d.seed==s],k,f,out)[0] for s in S]); p,c=t(d,k,f,out); o[a,n]=(p,max(v.std(ddof=1),np.sqrt(p*(100-p)/c*len(S))),v)
    with Pool(4) as p: Q=dict(zip([(a,s) for a in X for s in S],p.map(sea75.our,[(a,s) for a in X for s in S])))
    G=[('B7 gaps',(1,1),19.,5),('B7 center',(1,2),15.,5),('B8 gaps',(0,1),3.,3),('B8 center',(0,2),2.,3)]
    for a in X:
        T=[]
        for s in S: q=Q[a,s].reset_index(drop=True); q=q[~q.home_team.isin(('MTL','MON'))].assign(sp=q.spray.abs()); T.append(sea75.tab(q,1)[:,0])
        T=np.array(T)
        for n,(i,j),m,w in G: v=T[:,4*i+j]; o[a,n]=(v.mean(),v.std(ddof=1),v)
    print('row (MLB, within) | hb10 | hb12 (error) | off | room in errors: eight seasons, a six-season verdict | hb12 104-107, 112-115')
    lo=[]
    for n,m,w in [(r[0],r[3],r[4]) for r in R]+[(g[0],g[2],g[3]) for g in G]:
        p,s,v=o['hb12',n]
        if m is None: r=[x for x in R if x[0]==n][0]; m=t(M,r[1],r[2],r[5])[0]; print('  %-32s %5.1f     | %5.1f | %5.1f (%.1f)'%(n,m,o['hb10',n][0],p,s/8**.5)); continue
        z=(w-abs(p-m))/(s/8**.5); z6=(w-abs(p-m))/(s/6**.5); lo.append((z,n)); print('  %-32s %5.1f %d   | %5.1f | %5.1f (%.1f) | %+.1f | %5.1f %5.1f | %5.1f %5.1f%s'%(n,m,w,o['hb10',n][0],p,s/8**.5,p-m,z,z6,v[:4].mean(),v[4:].mean(),'' if z>=2 else '   <-- UNDER TWO'+('' if z>0 else ', OUT')))
    print('least room:',', '.join('%s %.1f'%(n,z) for z,n in sorted(lo)[:5]))
    r={}
    for a,s in Q:
        d=pd.concat([pd.read_csv(f,sep='\t',usecols=['game_pk','events'],low_memory=False) for f in glob.glob('%s/%s-%d/*.tsv.gz'%(D,a,s))]); n=2*d.game_pk.nunique(); r[a,s]={c:(d.events==c).sum()/n for c in ('single','double','triple')}
    r=pd.DataFrame(r).T; z=r.loc['hb12']-r.loc['hb10']; print('a team-game, hb12 less hb10: '+', '.join('%s %+.4f (%.4f)'%(c,z[c].mean(),z[c].std()/8**.5) for c in z))
