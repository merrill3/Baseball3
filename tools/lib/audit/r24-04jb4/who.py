# Shallow balls: who catches them, by feet out and seconds up; MLB / ours for 100, outfielders then infielders; and each infielder.   SCR=.. python3 who.py BALLS TOSS.f32
import sys,os; sys.path.insert(0,'tools/lib/audit/r24-04jb3'); B,F=sys.argv[1:3]; from front import *
b=pd.read_pickle(B+'.pkl').reset_index(drop=True); h=np.fromfile(B+'.hang','<f4').reshape(-1,6); b['r'],b['h']=h[:,0],h[:,1]; t=toss(F).drop_duplicates('i').set_index('i').reindex(range(len(b))); o=~b.events.isin(['single','double','triple','home_run','field_error'])&~b.bb_type.eq('ground_ball'); b['m']=np.where(o,b.hit_location,0); b['u']=np.where(t.outany==1,t.who+1,0)
R=[90,120,150,180,200,220,240,260,280]; H=[.8,1.5,2,2.5,3,3.5,4,4.5,5]
for n,lo,hi in(('outfielders',7,9),('infielders',1,6)):
    print(n+': MLB/ours for 100 (balls), columns seconds',H[:-1])
    for u,v in zip(R,R[1:]): print(' %3d'%u,' '.join('%3.0f/%-3.0f(%4d)'%(100*q.m.between(lo,hi).mean(),100*q.u.between(lo,hi).mean(),len(q)) if len(q)>40 else ' '*13 for q in(b[(b.r>=u)&(b.r<v)&(b.h>=x)&(b.h<y)] for x,y in zip(H,H[1:]))))
q=b[(b.r>=140)&(b.r<260)&(b.h<4)]; print('140 to 260 ft, under 4 s,',len(q),': each, for 100: MLB',' '.join('%d:%.1f'%(k,100*(q.m==k).mean()) for k in range(1,10)),'| ours',' '.join('%d:%.1f'%(k,100*(q.u==k).mean()) for k in range(1,10)))
