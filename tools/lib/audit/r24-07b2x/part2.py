# 7b2x part 2: MLB by counts.   python3 -I -W ignore part2.py > out/part2.txt   (after base644.py; needs /root/w/copy644)
import pandas as pd,numpy as np,json,subprocess,os,re,glob
H=os.path.dirname(os.path.abspath(__file__)); a=pd.read_pickle('/root/w/c644.pkl').reset_index(drop=True)
a['far']=np.hypot(a.x,a.yy); a['dir']=np.degrees(np.arctan2(a.x,a.yy))
f=lambda v:None if v!=v else round(float(v),2)
json.dump([[f(r.launch_speed),f(r.launch_angle),f(r.dir),f(r.far)] for r in a.itertuples()],open('/root/w/fin.json','w'))
subprocess.run(['node',H+'/flight644.js','/root/w/copy644','/root/w/fin.json','/root/w/fout.json'],check=True,env=dict(os.environ,LEVERS=open(H+'/../r24-07b2w/arms/hbfw.json').read()))
a['air']=[np.nan if v is None else v for v in json.load(open('/root/w/fout.json'))]
B={1:(63.64,63.64),2:(0,127.28),3:(-63.64,63.64)}
for b,(x,y) in B.items(): a['bag%d'%b]=np.hypot(a.x-x,a.yy-y)
S=pd.concat([pd.read_csv('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig').assign(y=y) for y in (2024,2025,2026)])[['y','player_id','sprint_speed']].drop_duplicates(['y','player_id']).set_index(['y','player_id']).sprint_speed
for b in (1,2,3): a['v%d'%b]=[S.get((y,int(i)),np.nan) if i==i else np.nan for y,i in zip(a.y,a['on_%db'%b])]
a['self']=a.t.str.contains('unassisted'); a.to_pickle('/root/w/d644.pkl')
def err(d,n,by=None):  # per 1000, the larger of the plays' error and the seasons'
    p=d/max(n,1); e=np.sqrt(max(p*(1-p),1/max(n,1)/max(n,1))/max(n,1))
    if by is not None and len(by)==3: e=max(e,np.std(by,ddof=1)/np.sqrt(3))
    return 1000*e
def row(name,q,b):
    q=q[q['on%d'%b]]; n=len(q); d=int(q['d%d'%b].sum()); g=q.groupby('y')['d%d'%b].agg(['sum','size']).reindex([2024,2025,2026]).fillna(0); r=(g['sum']/g['size'].clip(lower=1)).values
    print('%-42s %5d of %6d  per 1000 %6.1f (%.1f)   by year %s; count %s; a season %.0f'%(name,d,n,1000*d/max(n,1),err(d,n,r if n>=60 else None),' '.join('%.0f'%(1000*v) for v in r),' '.join('%d'%v for v in g['sum']),d/3))
a['g']=a.kind+np.where(a.of,' OF',' INF'); LI=a[a.g=='liner INF']
if __name__=='__main__':
    print('== by the kind of ball (words)')
    for b in (1,2,3):
        for g in ('liner INF','liner OF','fly OF','fly INF','pop INF','pop OF'): row('off %d %s'%(b,g),a[a.g==g],b)
    print('\n== by angle, whatever it is called, by who caught it')
    for b in (1,2,3):
        for w,o in (('INF',False),('OF',True)):
            for z in ('<10','10-25','25-50','>50'): row('off %d %s %s'%(b,w,z),a[(a.of==o)&(a.z==z)],b)
    print('\n== liners to infielders: by angle')
    for b in (1,2,3):
        for lo,hi in ((-90,0),(0,5),(5,10),(10,15),(15,20),(20,60)): row('off %d la %d to %d'%(b,lo,hi),LI[(LI.launch_angle>=lo)&(LI.launch_angle<hi)],b)
    print('\n== who caught it')
    for b in (1,2,3):
        for w in ('P','1B','2B','SS','3B','C'): row('off %d %s'%(b,w),LI[LI.who==w],b)
    print('\n== by whom he was put out: his own foot or tag (unassisted) / all, liners at infielders')
    for b in (1,2,3): q=LI[LI['d%d'%b]]; print(b,'own',int(q.self.sum()),'of',len(q),q.groupby('y').self.agg(['sum','size']).values.tolist(),q.groupby('who').self.agg(['sum','size']).to_dict('index'))
    print('\n== feet from the bag he left (Savant\'s mark), liners at infielders')
    for b in (1,2,3):
        for lo,hi in ((0,20),(20,35),(35,50),(50,70),(70,90),(90,200)): row('off %d %d to %d ft'%(b,lo,hi),LI[(LI['bag%d'%b]>=lo)&(LI['bag%d'%b]<hi)],b)
    print('\n== seconds in the air (worked out)')
    for b in (1,2,3):
        for lo,hi in ((0,.7),(.7,.85),(.85,1),(1,1.2),(1.2,1.5),(1.5,9)): row('off %d %.2f to %.2f s'%(b,lo,hi),LI[(LI.air>=lo)&(LI.air<hi)],b)
    print('\n== exit speed')
    for b in (1,2,3):
        for lo,hi in ((0,75),(75,85),(85,95),(95,102),(102,130)): row('off %d %d to %d mph'%(b,lo,hi),LI[(LI.launch_speed>=lo)&(LI.launch_speed<hi)],b)
    print('\n== second (or the base ahead) taken or not; first held by the first baseman')
    row('off 1, second empty',LI[~LI.on2],1); row('off 1, second taken',LI[LI.on2],1); row('off 2, first empty',LI[~LI.on1],2); row('off 2, first taken',LI[LI.on1],2)
    print('\n== the count and outs. Full with one out: he may be running')
    a['full']=(a.balls==3)&(a.strikes==2); a['air3']=np.where(a.g=='liner INF','liner INF',np.where(a.g=='liner OF','liner OF','fly or pop'))
    for b in (1,2):
        for g in ('liner INF','liner OF','fly or pop'):
            q=a[(a.air3==g)]
            for o in (0,1): row('off %d %s out %d full'%(b,g,o),q[q.full&(q.outs_when_up==o)],b); row('off %d %s out %d not full'%(b,g,o),q[~q.full&(q.outs_when_up==o)],b)
    q=a[(a.on1)&(a.outs_when_up==1)&a.full]; print('on first, one out, full: forced (always) ',len(q))
    print('\n== by the count, off first, second empty, under two out: balls-strikes')
    for g in ('liner INF','fly or pop','liner OF'):
        for c,m in (('0-0',(0,0)),('2-0,3-1,2-1,1-0 ahead',None),('x-2 not full',2),('full',3)):
            q=a[(a.air3==g)&~a.on2]; 
            k=(q.balls==0)&(q.strikes==0) if m==(0,0) else (q.balls>q.strikes)&(q.strikes<2) if m is None else (q.strikes==2)&(q.balls<3) if m==2 else q.full
            row('off 1 %s %s'%(g,c),q[k],1)
    print('\n== sprint speed (ft/s), liners at infielders; then flies and pops')
    for b in (1,2):
        for lo,hi in ((0,26),(26,27),(27,28),(28,29),(29,33)): row('off %d %d to %d ft/s'%(b,lo,hi),LI[(LI['v%d'%b]>=lo)&(LI['v%d'%b]<hi)],b)
    q=a[a.air3!='liner INF']
    for lo,hi in ((0,26),(26,27),(27,28),(28,29),(29,33)): row('off 1 in the air %d to %d ft/s'%(lo,hi),q[(q.v1>=lo)&(q.v1<hi)],1)
    print('\n== what else happened to him on such a ball')
    for b in (1,2,3): q=LI[LI['on%d'%b]&~LI['d%d'%b]]; print('off',b,'not doubled off',len(q),'out going on',int((q['e%d'%b]==0).sum()),'moved up or scored',int((q['e%d'%b].fillna(b)>b).sum()))
