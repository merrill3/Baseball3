# 7b2f4 (560): where outfielders start, read back the same way for MLB (Savant's plays, r24-07b2f3/spots.py's /root/w/ofs.pkl) and for our seasons (spot60.js): home fielders, less the mean of his park, batter's side, position and season; Savant's 15 ft cells (x = 15k - 7, y = 15k + 8) put on ours too, and their 4.3 ft taken out of both spreads.   python3 -W ignore spread.py "SEEDS" ARM ..    (WHO=all: all three outfielders on every ball in play, not the one who had a ball launched 10 up)
import sys,os,json,numpy as np,pandas as pd
S=sys.argv[1].split(); A=sys.argv[2:]; c2=15*15/12; P=[10,25,50,75,90]; PK=['team','side','pos','y']
def base(d):
    d['r']=np.hypot(d.sx,d.sy); d['a']=np.degrees(np.arctan2(d.sx,d.sy)); g=d.groupby(PK); n=g.r.transform('size'); d=d[n>=30].copy(); g=d.groupby(PK); d['dr']=d.r-g.r.transform('mean'); d['da']=(d.a-g.a.transform('mean'))/57.3*d.r; return d
def sd(d,cell=1):
    k=d.groupby(PK).ngroups; f=lambda v:(max(0,(v**2).sum()/(len(v)-k)-(c2 if cell else 0)))**.5; return f(d.dr),f(d.da)
M=pd.read_pickle('/root/w/ofs.pkl'); M=M[M.home==1]; m=base(M)
def ours(a,cells=True,luck=True):
    R=[]
    for s in S:
        o=np.fromfile('/root/w/r8/%s-%s.spots'%(a,s),'f4').reshape(-1,19).astype(float); K=json.load(open('/root/w/r8/%s-%s.parks'%(a,s))); t=np.repeat([k[1] for k in K],np.diff([k[0] for k in K]+[len(o)]))
        for i,p in enumerate((7,8,9)):
            w=np.ones(len(o),bool) if os.environ.get('WHO')=='all' else (o[:,6]==p)&(o[:,4]>=10); j=(13 if luck else 7)+2*i; R.append(pd.DataFrame(dict(sx=o[w,j],sy=o[w,j+1],side=np.where(o[w,0]>0,'L','R'),pos=p,team=t[w],y=s,on=o[w,1])))
    d=pd.concat(R); d=d[d.team!='MTL'].reset_index(drop=True)
    if cells: d['sx']=np.round((d.sx+7)/15)*15-7; d['sy']=np.round((d.sy-7.5-8)/15)*15+8+7.5
    return base(d)
q=lambda v:' '.join('%6.1f'%x for x in np.percentile(v,P))
def line(n,d,cell=1): 
    for t,e in (('left',d[d.pos==7]),('center',d[d.pos==8]),('right',d[d.pos==9]),('all',d)): r,a=sd(e,cell); print('%-22s %-6s deep %4.1f across %4.1f | 10 25 50 75 90 deep %s | across %s | %d'%(n,t,r,a,q(e.dr),q(e.da),len(e)))
line('MLB',m)
for a in A:
    line(a+', as MLB is read',ours(a)); line(a+', true feet',ours(a,False),0); line(a+', without the luck',ours(a,False,False),0)
