# What a season should show: today's own outcomes by place, type, count and side, laid on an arm's places from paper, then walked through the counts.   python3 -I expect.py DIR,DIR NAME=paper.tsv.gz ..
# (hitters and umpires keep their habits by place; the row "today" is the same sum on today's own places, for the method's own error)
import pandas as pd,numpy as np,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from season10b import read
d=read(sys.argv[1]); d['same']=(d.stand==d.p_throws).astype(int); D=d.description; X=D=='hit_into_play'; d['o']=np.select([D.isin(['ball','blocked_ball']),D=='called_strike',D.isin(['swinging_strike','swinging_strike_blocked','foul_tip']),D=='foul',X],[0,1,2,3,4],5)
LW={'single':.88,'double':1.25,'triple':1.58,'home_run':2.03}; d['w']=np.where(X,d.ev.map(LW).fillna(0),0.); d['hr']=(X&(d.ev=='home_run')).astype(float); d=d[(d.balls<4)&(d.strikes<3)]
FAM={'FF':0,'SI':1,'FC':1,'SL':2,'ST':2,'CU':3,'CH':4,'FS':4}
def key(q):
    ins=np.where(q.stand=='R',-q.plate_x,q.plate_x); x=np.clip(np.floor((ins+2.4)/.2),0,23).astype(int); z=np.clip(np.floor((q.plate_z+.4)/.2),0,27).astype(int); return x*28+z
d['b']=key(d); d['f']=d.t.map(FAM); g=d.groupby(['b','f','strikes']); tab=np.zeros((672,5,3,8)); n=np.zeros((672,5,3))
for i in range(6): np.add.at(tab[...,i],(d.b.values,d.f.values.astype(int),d.strikes.values.astype(int)),(d.o.values==i))
np.add.at(tab[...,6],(d.b.values,d.f.values.astype(int),d.strikes.values.astype(int)),d.w.values); np.add.at(tab[...,7],(d.b.values,d.f.values.astype(int),d.strikes.values.astype(int)),d.hr.values); np.add.at(n,(d.b.values,d.f.values.astype(int),d.strikes.values.astype(int)),1)
p2=tab.sum(1,keepdims=True)/np.maximum(n.sum(1,keepdims=True),1)[...,None]; P=(tab+20*p2)/(n+20)[...,None]     # thin cells lean on all types
# a cell's own count effect (hitters and umpires by balls): today's rate over the table's, by count and type
def rows(q):
    q=q.assign(b=key(q),f=q.t.map(FAM).astype(int),bs=q.balls.astype(int)*3+q.strikes.astype(int)); R=P[q.b.values,q.f.values,q.strikes.values.astype(int)]; return pd.DataFrame(R,columns=list('BCSFXHwh')).groupby([q.bs.values,q.t.values,q.same.values]).mean()
sh=d.groupby([(d.balls*3+d.strikes).astype(int).values,d.t.values,d.same.values]).size(); base=rows(d); real=pd.concat([(d.o==i).groupby([(d.balls*3+d.strikes).astype(int).values,d.t.values,d.same.values]).mean() for i in range(6)]+[d.groupby([(d.balls*3+d.strikes).astype(int).values,d.t.values,d.same.values])[c].mean() for c in ('w','hr')],axis=1); real.columns=list('BCSFXHwh'); fix=(real/base.clip(lower=1e-6)).clip(.5,2)
def walk(r):
    r=(r*fix).reindex(sh.index); r=r.fillna(real); s=r[list('BCSFXH')].sum(axis=1); r=r.div(s,axis=0); c=(r.mul(sh,axis=0)).groupby(level=0).sum().div(sh.groupby(level=0).sum(),axis=0); v={0:1.}; K=B=H=W=R=N=0
    for b in range(4):
        for s in range(3):
            i=b*3+s; a=v.get(i,0); q=c.loc[i]; st=1/(1-q.F) if s==2 else 1; N+=a*st; x=a*st; k=q.C+q.S+(q.F if s<2 else 0); H+=x*q.H; W+=x*q.w; R+=x*q.h
            if s<2: v[i+1]=v.get(i+1,0)+x*k
            else: K+=x*(q.C+q.S)
            if b<3: v[i+3]=v.get(i+3,0)+x*q.B
            else: B+=x*q.B
    return dict(K=100*K,BB=100*B,HBP=100*H,HR=37.9*R,pitches=N,woba=W+.69*B+.72*H)
t=walk(base); print('today   ',{k:round(v,3) for k,v in t.items()})
for a in sys.argv[2:]:
    nm,f=a.split('='); q=pd.read_csv(f,sep='\t'); q['t']=q.pitch_type; q['same']=(q.stand==q.p_throws).astype(int); r=walk(rows(q)); print('%-8s'%nm,{k:round(v,3) for k,v in r.items()},'| runs a team-game against today %+.2f'%((r['woba']-t['woba'])/1.2*37.9))
