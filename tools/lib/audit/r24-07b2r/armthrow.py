# 7b2r, 549b: how hard outfielders really throw on a tag-up: Savant's own mph for each throw (fetcharm.sh), joined by play id to third-to-home flies (plays.pkl), beside the fielder's arm-strength figure, which is what our throw takes. python3 -W ignore armthrow.py
from turn49 import *
import json
T=[]
for f in sorted(glob.glob('/root/w/arm/t/*.json')): T+=[(r['play_id'],r['fielder_id'],r['year'],r['pos'],r['metric']) for r in json.load(open(f))]
T=pd.DataFrame(T,columns='play fid2 y2 pos2 mph'.split()).dropna(subset=['mph']); T=T[T.pos2.between(7,9)]
J=pd.read_pickle('/root/w6/plays.pkl'); J=J[J.kind=='f3h'][['ab','play']].drop_duplicates('ab')
f=MM[(MM.kind=='f3h')&(MM.la<=50)].merge(J,on='ab').merge(T.drop_duplicates('play'),on='play',how='left'); f['got']=f.mph.notna(); f['same']=f.fid2==f.fid; f['sh']=f.mph/f.arm; OK=f[f.got&f.same]
if __name__=='__main__':
    print('throws',len(T),'by year',T.groupby('y2').size().to_dict()); p=T.groupby(['fid2','y2']).mph; print('players with 50 throws up: top 10 of 100 average %.1f; middle throw %.1f; every throw 10 25 50 75 90 %s'%(np.mean([np.sort(g.values)[-max(1,round(.1*len(g))):].mean() for _,g in p if len(g)>=50]),np.mean([g.median() for _,g in p if len(g)>=50]),pc(T.mph,'%4.0f')))
    q=T.merge(A[['fid','y','arm_of']],left_on=['fid2','y2'],right_on=['fid','y']); g=q.groupby(['fid2','y2']).agg(n=('mph','size'),top=('mph',lambda v:np.sort(v.values)[-max(1,round(.1*len(v))):].mean()),arm=('arm_of','first')).query('n>=50'); print('Savant figure against the top 10 of 100 of its own list: mean gap %+.2f mph, sd %.2f, players %d'%((g.arm-g.top).mean(),(g.arm-g.top).std(),len(g)))
    print('third to home flies %d, a throw listed on %.0f of 100 (tried %.0f, held %.0f)'%(len(f),100*f.got.mean(),100*f[f.tried==1].got.mean(),100*f[f.tried==0].got.mean()))
    def row(t,x): print('  %-28s %5d | mph %s | of his arm figure %s | mean %.3f'%(t,len(x),pc(x.mph,'%5.1f'),pc(x.sh,'%4.2f'),x.sh.mean()))
    row('all',OK); row('tried',OK[OK.tried==1]); row('held',OK[OK.tried==0]); row('out',OK[OK.out==1])
    for l,(n,x) in enumerate((('2024, 2025',OK[OK.y.isin([2024,2025])]),('2026',OK[OK.y==2026]))): row(n,x)
    C=OK[OK.m.abs()<.75]; print(' close enough to matter (our clock within .75 s):'); row('all',C); row('2024, 2025',C[C.y.isin([2024,2025])]); row('2026',C[C.y==2026]); row('tried',C[C.tried==1])
    for a,b in zip(E[:-1],E[1:]): row('angle %d to %d'%(a,b),C[C.A.between(a,b,inclusive='left')])
    for a,b in ((170,230),(230,260),(260,290),(290,320),(320,400)): row('throw %d to %d ft'%(a,b),C[C.L.between(a,b)])
    for a,b in ((0,84),(84,88),(88,92),(92,120)): row('arm figure %d to %d'%(a,b),C[C.arm.between(a,b,inclusive='left')])
    row('came in 15 up',C[C.came>15]); row('went back 15 up',C[C.came<-15])
    s=C.sh.clip(.4,1.2); d=tt(C.L,C.mph)-tt(C.L,C.arm); print('seconds our throw home gains by taking his arm figure instead of what he threw (close ones): 10 25 50 75 90 %s | mean %+.2f'%(pc(d),d.mean()))
    # the fit again with his measured throw in our clock, where one is listed; and with it, the turn
    print('\nthe fit again (throws of 170 to 360 ft, a throw listed): clock left, ours as it is | with the throw he made | and by the angle, with the throw he made')
    X=OK[OK.L.between(170,360)&(OK.mph>60)]; 
    for n,x in (('24-25',X[X.y.isin([2024,2025])]),('2026',X[X.y==2026]),('six',X)):
        z=x.assign(m=x.m+tt(x.L,x.mph)-tt(x.L,x.arm)); a,b=best(cells(x))[0],best(cells(z))[0]; print('  %-6s %5d | %+.2f (%.2f) | %+.2f (%.2f), asks %+.2f | '%(n,len(x),*clk(x,a),*clk(z,b),b[3])+' ; '.join('%d to %d %+.2f (%.2f)'%(i,j,*clk(z[z.A.between(i,j,inclusive='left')],b)) for i,j in zip(E[:-1],E[1:])))
