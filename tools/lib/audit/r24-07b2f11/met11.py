# 7b2f11 (664), parts 1 and 2: where an infielder meets the ball: feet from home less his start's on that play (minus: nearer home), 10th 50th 90th (the middle's error) balls.   python3 -I -W ignore met11.py MLB | OURS [ARM] | EXACT [ARM]
import sys; sys.path.insert(0,'.'); from lib664 import *
W=ARG[0]; ARM=ARG[1] if len(ARG)>1 else 'like2'; F={'MLB':mlbmet,'OURS':lambda s:ourmet(ARM,s),'EXACT':lambda s:ourmet(ARM,s,True)}[W]; SD=(1,) if W=='EXACT' else (1,2,3); FR={s:F(s) for s in SD}; G=lambda s:FR[s]
P=lambda c:pool(G,c,SD); had=lambda z:z[z.hit==0] if W=='MLB' else z[~z.hit]
print(W,ARM if W!='MLB' else '','fielded low balls %d; of them outs and errors %d, infield hits %d'%(len(FR[1]),len(had(FR[1])),len(FR[1])-len(had(FR[1]))))
ST=[('nobody on',lambda z:z[z.bases==0]),('man on first only',lambda z:z[z.bases==1]),('infield in',lambda z:z[z.inn])]
print('A. outs and errors, by position and speed'); 
for n,st in ST:
    for p in (5,6,4,3): print('  %-18s %-6s '%(n,NM[p])+' | '.join('%s %s'%(SN[i],show(P(lambda z:ev_(st(had(z)),i).pipe(lambda q:q[q.pos==p])))) for i in range(4)))
print('B. outs and errors, nobody on, by feet to the side'); 
for p in (5,6,4,3):
    for k in range(5): print('  %-6s %-6s '%(NM[p],DN[k])+' | '.join('%s %s'%(SN[i],show(P(lambda z:sd_(ev_(ST[0][1](had(z)),i),k).pipe(lambda q:q[q.pos==p])))) for i in range(4)))
print('C. nobody on: outs and errors | infield hits | both')
hit=lambda z:z[z.hit==1] if W=='MLB' else z[z.hit]
for p in (5,6,4,3):
    for i in range(4): f=lambda h:P(lambda z:ev_(ST[0][1](h(z)),i).pipe(lambda q:q[q.pos==p])); print('  %-6s %-5s '%(NM[p],SN[i])+' | '.join(show(f(h)) for h in (had,hit,lambda z:z)))
print('D. under 75 mph, nobody on, by the batter\'s speed in thirds (slow, middle, fast), outs and errors | both')
c=np.nanquantile(FR[1].sp,[1/3,2/3]); print('  cuts, ft/s',np.round(c,1)); T=((0,c[0]),(c[0],c[1]),(c[1],99))
for p in (5,6,4,3): print('  %-6s '%NM[p]+' || '.join(' | '.join(show(P(lambda z:ev_(ST[0][1](h(z)),0).pipe(lambda q:q[(q.pos==p)&(q.sp>=a)&(q.sp<b)]))) for a,b in T) for h in (had,lambda z:z)))
if W=='MLB':
    print('E. the middle by year 2024 2025 2026, outs and errors, nobody on')
    for p in (5,6,4,3): print('  %-6s '%NM[p]+' | '.join('%s '%SN[i]+' '.join('%.1f'%P(lambda z:ev_(ST[0][1](had(z)),i).pipe(lambda q:q[(q.pos==p)&(q.y==y)]))[1] for y in (2024,2025,2026)) for i in range(4)))
z=had(FR[1]); z=z[z.bases==0]; print('F. feet from home, nobody on, outs: met; start:',' '.join('%s %.1f; %.1f'%(NM[p],z.met[z.pos==p].mean(),z.dep[z.pos==p].mean()) for p in (5,6,4,3)))
if W=='EXACT':
    print('G. seconds against holding his depth (2B 3B SS, outs, nobody on): the ball had sooner | less throw time (minus: longer throw) | in all sooner at first; 10th 50th 90th'); o,t,d,LG=all4(ARM); z=z[z.pos>=4]; r=z.row.values; i=(z.pos.values-3); R=z.dep.values; ti=t[r]; di=d[r]; RRk=np.clip((R-40)/5,0,38); a=np.floor(RRk).astype(int); w=RRk-a; b=np.minimum(a+1,38); n=np.arange(len(r)); ok=(ti[n,a]>=0)&(ti[n,b]>=0); th=ti[n,a]*(1-w)+ti[n,b]*w; g=di[n,b]; arm=LG[r,i*4+3]
    def tt(D): u=np.clip((D-100)/200,0,1); return .05+D/(arm*1.46667*(.9-.22*u))
    hx,hy=R*np.sin(np.radians(g)),R*np.cos(np.radians(g)); A=th-z.t.values; B=tt(np.hypot(hx-BAG[0],hy-BAG[1]))-tt(np.hypot(z.x-BAG[0],z.y-BAG[1]))
    deep=(z.met.values>=R)
    for k in range(4): m=ok&(z.ev.values>=SPD[k][0])&(z.ev.values<SPD[k][1]); print('  %-6s balls %6d (never got to his depth %d; met at or past it %.0f of 100): '%(SN[k],m.sum(),((~ok)&(z.ev.values>=SPD[k][0])&(z.ev.values<SPD[k][1])).sum(),100*deep[m].mean())+' | '.join(' '.join('%.2f'%v for v in np.quantile(x[m],[.1,.5,.9])) for x in (A,B,A+B)))
if W=='MLB': np.save('/root/w/place664.npy',np.array([[[P(lambda z:sd_(ev_(ST[0][1](had(z)),i),k).pipe(lambda q:q[q.pos==p]))[1] for k in range(5)] for i in range(4)] for p in (3,4,5,6)]))   # part 4 reads it: first second third short x speed x feet aside
