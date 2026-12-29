# 7b2u: our side, seasons 651 to 654 on hbfw2 (ours658.sh's .st files), in mlb658.py's shape: /root/w/O.pkl (P, C, T; y is the season). Counts only.   python3 -I -W ignore ours658.py
import pandas as pd,numpy as np,pickle
from concurrent.futures import ProcessPoolExecutor as Pool
N='gid inn h outs b s lead bat r1 r2 r3 v1 v2 v3 j1 j2 j3 left p club go saw true ch sb cs adv wild pa_'.split()
A='y gid club p left inn outs lead occ r1 r2 r3 v1 v2 v3 j1 j2 j3 pa b s'.split()
def one(y):
    d=pd.read_csv('/root/w/r658/hbfw2-%d.st'%y,sep='\t',header=None,names=N,dtype={'r1':str,'r2':str,'r3':str,'pa_':str},keep_default_na=False); d['y']=y; d['gid']=y*10000+d.gid; d['occ']=(d.r1!='0')*1+(d.r2!='0')*2+(d.r3!='0')*4
    key=d.gid.astype(str)+'/'+d.inn.astype(str)+'/'+d.h.astype(str)+'/'+d.bat; d['pa']=y*10**7+((key!=key.shift())|((d.b+d.s)==0)).cumsum()
    st=(d.sb|d.cs)>0; X=d.ch=='X'
    d['fate']=np.select([d.go==0,st,X,d.ch=='F',(d.ch=='B')&(d.b==3),d.ch.isin(['H','I']),(d.wild&1)>0,d.pa_=='K'],['-','steal','met','foul','walk','hbp','wild','strikeout'],'other')
    T=[]
    for q in (0,1):
        t=d[((d.sb|d.cs).values>>q&1)>0]; T.append(t[A].assign(base=q+1,who=t['r%d'%(q+1)],v=t['v%d'%(q+1)],out=(t.cs.values>>q&1),code=np.where(t.cs.values>>q&1,'CS','SB'),two=((t.go==3))*1,pick=0,dirt=0,wild=0,more=0,behind=0,onpitch=1,k=t.pa_=='K',first=0,bad=((t.wild&2)>0)*1,over=0))
    T=pd.concat(T); F=d[(d.b+d.s)==0]; C=[]
    for q in (0,1,2):
        c=F[(F.occ.values>>q&1>0)&((q==2)|(F.occ.values>>(q+1)&1==0))]; C.append(c[A].assign(base=q+1,who=c['r%d'%(q+1)],v=c['v%d'%(q+1)],jump=c['j%d'%(q+1)]))
    C=pd.concat(C).merge(T.groupby(['pa','base','who']).agg(tr=('out','size'),o=('out','max')).reset_index(),how='left',on=['pa','base','who']); C['tr']=(C.tr>0)*1; C['o']=C.o.fillna(0); return d,C,T
if __name__=='__main__':
    with Pool(4) as p: z=list(p.map(one,(651,652,653,654)))
    P,C,T=[pd.concat([x[i] for x in z],ignore_index=True) for i in (0,1,2)]; pickle.dump(dict(P=P,C=C,T=T),open('/root/w/O.pkl','wb'))
    print('pitches with a man on',len(P),'chances',C.groupby('base').size().to_dict(),'tries',T.groupby(['base','code']).size().to_dict(),'by season',T.groupby(['y','base']).size().to_dict(),'games',P.groupby('y').gid.nunique().to_dict())
