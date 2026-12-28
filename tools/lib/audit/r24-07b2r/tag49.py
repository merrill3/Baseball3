# 7b2r (549), Part 2.8: MLB's caught flies with a runner on third or second, fewer than two out, by our own tag-up clock on the same ball (its written place, his sprint speed, the fielder's measured arm): how often he went, how many were out; Savant's estimate for third to home beside it; ours in the seasons. python3 -W ignore tag49.py
from both import *
import glob
M=mlb(range(2021,2027)); M=M[M.kind.isin(['f3h','f2t'])].copy(); A=pd.concat(pd.read_csv(f,encoding='utf-8-sig').assign(y=int(f[-8:-4])) for f in glob.glob('/root/w/lb/arm-*.csv')+glob.glob('/root/w21/lb/arm-*.csv'))[['player_id','y','arm_lf','arm_cf','arm_rf','arm_of']].drop_duplicates(['player_id','y']).rename(columns={'player_id':'fid'})
M['fid']=np.select([M.pos==7,M.pos==8,M.pos==9],[M.fielder_7,M.fielder_8,M.fielder_9]); M=M.merge(A,on=['fid','y'],how='left'); M['arm']=np.select([M.pos==7,M.pos==8,M.pos==9],[M.arm_lf,M.arm_cf,M.arm_rf]); M['arm']=M.arm.fillna(M.arm_of).fillna(M.pos.map({7:86.6,8:87.,9:89.}))
a=np.radians(M.p); x,y=M.far*np.sin(a),M.far*np.cos(a); hm=M.kind=='f3h'; M['L']=np.where(hm,np.hypot(x,y),np.hypot(x+63.64,y-63.64)); v=M.v.fillna(27.3); M['run']=v/20+(90-v*v/40)/v
tt=lambda D,arm:.05+D/(arm*1.46667*(.9-.22*np.clip((D-100)/200,0,1)))
M['m']=.93+tt(M.L,M.arm)+.12-(.1+M.run); O=ours(); O=O[O.kind.isin(['f3h','f2t'])].copy(); hm=O.kind=='f3h'; O['m']=O.true; O['L']=np.where(hm,np.hypot(O.px,O.py),np.hypot(O.px+63.64,O.py-63.64))
if __name__=='__main__':
    B=[-9,-1.2,-.9,-.75,-.6,-.45,-.3,-.15,0,.15,.3,.45,.6,.9,1.2,9]; J=pd.read_pickle('/root/w6/plays.pkl'); J=J[J.kind=='f3h'][['ab','pp']]
    for k in ('f3h','f2t'):
        m,o=M[M.kind==k],O[(O.kind==k)]; print('\n== %s, by our clock (seconds to spare, + safe): plays, tried, out of 100 tries: MLB 2021 to 2025 | 2026 | ours in the seasons (pop-ups, over 50 degrees, apart: never sent)'%KN[k]); f=lambda x:'%5d %3.0f %5.1f'%(len(x),100*x.tried.mean(),100*x[x.tried==1].out.mean()) if len(x)>=15 else '%5d   .     .'%len(x)
        for i in range(len(B)-1): g=lambda d:d[(d.m>B[i])&(d.m<=B[i+1])]; print('   %5.2f to %5.2f | %s | %s | %s'%(B[i],B[i+1],f(g(m[m.y<2026])),f(g(m[m.y==2026])),f(g(o[o.sk==6]))))
        for n,d in (('MLB',m),('ours',o)): print('   %-5s seconds to spare 10 25 50 75 90: %s | feet of throw %s | launch over 50: %.1f of 100, tried there %.0f'%(n,pc(d.m),pc(d.L,'%4.0f'),100*(d.la>50).mean(),100*d[d.la>50].tried.mean()))
        for u in (0,1): x=m[m.outs==u]; print('   MLB with %d out: at -.6 to -.3 tried %.0f, -.3 to 0 tried %.0f, 0 to .3 tried %.0f'%(u,*[100*x[x.m.between(*z)].tried.mean() for z in ((-.6,-.3),(-.3,0),(0,.3))]))
    q=M[M.kind=='f3h'].merge(J,on='ab'); print('\nthird to home by Savant\'s estimate: plays | tried | out of 100 tries | our seconds to spare, mean')
    for c,x in q.groupby(pd.cut(q.pp,[-9,.1,.2,.3,.4,.5,.6,.7,.8,.9,.97,9])): print('   %-14s %5d | %3.0f | %5.1f | %+.2f'%(c,len(x),100*x.tried.mean(),100*x[x.tried==1].out.mean(),x.m.mean()))
    q=M[(M.kind=='f3h')&(M.L.between(200,300))]; print('\n200 to 300 ft of throw: by launch (20 30 40 50 60): tried, out',' | '.join('%d: %.0f %.1f, our clock %+.2f (%d)'%(l,100*x.tried.mean(),100*x[x.tried==1].out.mean(),x.m.mean(),len(x)) for l,x in q.groupby((q.la//10*10).astype(int)) if len(x)>30))
