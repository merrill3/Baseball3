# 7b2f7 (624), part 6, a check: seasons on g8, today's legs and scatter against the candidate's: low balls (launch under 9.5: Savant's whole degrees), Montreal out; runs and homers of all games.   run.py seas7.py SEEDS=607,608,.. ARM ..
import sys,glob,numpy as np,pandas as pd
S=[int(s) for a in sys.argv if a[:6]=='SEEDS=' for s in a[6:].split(',')]; A=[a for a in sys.argv[1:] if '=' not in a]
C='ev la L code had foul park air bases outs aa sp g far x3 y3 x4 y4 x5 y5 x6 y6 tp'.split(); PO=('P','C','1B','2B','3B','SS')
def one(a,s): d=pd.DataFrame(np.fromfile('/root/w/s6/%s-%s.f32'%(a,s),'f4').reshape(-1,23).astype('f8'),columns=C); d=d[(d.foul==0)&(d.park!=-1)]; d['hit']=d.code.between(8,11); d['thru']=d.had.between(6,8); d['out']=~d.hit&(d.code!=7); return d
def runs(a,s):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=['game_pk','bat_score','post_bat_score','events','home_team']) for f in glob.glob('/root/w/s6/%s-%s.d/*.tsv.gz'%(a,s))]); d=d[d.home_team!='MTL']; n=d.game_pk.nunique(); return (d.post_bat_score-d.bat_score).clip(lower=0).sum()/n/2,(d.events=='home_run').sum()/n/2
q=pd.read_pickle('/root/w/q.pkl'); print('MLB through; outs of 100; infield hits; outs of 1,000 by P C 1B 2B 3B SS')
for y in (2024,2025,2026): x=q[q.y==y]; t=x.pos>=7; print('  %d %.1f; %.1f; %.1f; %s'%(y,1000*t.mean(),100*x.out.mean(),1000*((x.hit==1)&~t).mean(),' '.join('%.0f'%(1000*(x.out&(x.pos==p)).mean()) for p in range(1,7))))
R={}
for a in A:
    r=[]
    for s in S: d=one(a,s); l=d[d.la<9.5]; r.append([1000*l.thru.mean(),100*l.out.mean(),1000*(l.hit&~l.thru).mean()]+[1000*(l.out&(l.had==i)).mean() for i in range(6)]+[1000*(d.hit&(d.code<11)).sum()/(d.code<11).sum(),100*(l.code==5).sum()/((l.bases%2==1)&(l.outs<2)).sum()]+list(runs(a,s)))
    R[a]=np.array(r); print('%-6s'%a,'through %.1f; outs %.1f; infield hits %.1f; %s | hits of 1,000 in play %.1f, double plays of 100 chances %.1f | runs %.2f, homers %.2f a team a game'%(*R[a].mean(0)[:3],' '.join('%.0f'%v for v in R[a].mean(0)[3:9]),*R[a].mean(0)[9:]),'| through by season',' '.join('%.1f'%v for v in R[a][:,0]))
    d=pd.concat([one(a,s) for s in S]); d=d[d.la<9.5]; k=pd.cut(d.ev,[0,70,85,95,140],labels=False); print('       by speed 0 70 85 95: through',' '.join('%.0f'%(1000*v) for v in d.thru.groupby(k).mean()),'outs',' '.join('%.1f'%(100*v) for v in d.out.groupby(k).mean()),'| R, L through',' '.join('%.1f'%(1000*d.thru[d.L==h].mean()) for h in (0,1)))
if len(A)>1: d=R[A[-1]]-R[A[0]]; print('last less first (error):',' '.join('%+.2f (%.2f)'%(v,e) for v,e in zip(d.mean(0),d.std(0,ddof=1)/len(S)**.5)))
