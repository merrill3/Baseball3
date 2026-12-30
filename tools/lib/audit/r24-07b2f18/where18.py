# 7b2f18 (683), part 1: which balls the pitcher touches first, MLB beside t3e: by feet to the side of the mound's line and exit speed, chops apart; the seconds he had; who has the soft chops he doesn't, by zone.   python3 -I -W ignore where18.py ARM NSET
import os,sys; H=os.path.dirname(os.path.abspath(sys.argv[0])); os.chdir(H); AV=sys.argv[1:]; exec(open('lib18.py').read())
A,NS=AV[0],int(AV[1]); M=mlb18(); o,W,T,k=ours18(A,NS); M['pw']=(M.man==1)*1.; NM,NO=len(M),len(o); M['s']=np.abs(M.side); o['s']=np.abs(o.side)
R=[('chop' if c else 'flat')+' '+n for c in (0,1) for n,_,_ in E5]
def tab(d,n,f):
    b=np.digitize(d.ev,[75,85,95,105]); out=[]
    for c in (0,1):
        for e in range(5):
            m=(d.chop==c)&(b==e); out.append([f(d[m&(np.digitize(d.s,SB[1:-1])==i)],n) for i in range(6)]+[f(d[m],n)])
    return np.array(out)
print('low balls: MLB %d, ours %d (%s), touched share of balls by the glove %.2f; MLB without a place %.1f of 100 of his'%(NM,NO,A,k,100*M.s[M.pw>0].isna().mean()))
print('\n1. he touches first, of 1,000 low balls, by feet to the side at 55 ft: MLB / ours; then, of 100 balls of that row and place, how many are his'); print('%-10s'%''+''.join('%14s'%s for s in SN+['all']))
a,b=tab(M,NM,lambda d,n:1000*d.pw.sum()/n),tab(o,NO,lambda d,n:1000*d.pw.sum()/n); ra,rb=(tab(z,1,lambda d,n:100*d.pw.sum()/max(1,len(d))) for z in (M,o)); na,nb=(tab(z,q,lambda d,n:1000*len(d)/n) for z,q in ((M,NM),(o,NO)))
for i,r in enumerate(R): print('%-10s'%r+''.join('%14s'%('%.2f/%.2f'%(a[i,j],b[i,j])) for j in range(7)))
print(' of 100 there'); [print('%-10s'%r+''.join('%14s'%('%.0f/%.0f'%(ra[i,j],rb[i,j])) for j in range(7))) for i,r in enumerate(R)]
print(' all low balls there, of 1,000'); [print('%-10s'%r+''.join('%14s'%('%.1f/%.1f'%(na[i,j],nb[i,j])) for j in range(7))) for i,r in enumerate(R)]
print('\n2. ours: seconds he had on the balls he touches first (10th 50th 90th), and of 1,000 low balls by those seconds; his count over MLB\'s')
for i,n in enumerate(KN):
    d=o[(o.pw>0)&(o.kind==i)]; t=np.where(d.mt>0,d.mt,d.tn); print('  %-14s %s | <.55 %.1f .55-.65 %.1f .65-.8 %.1f .8-1 %.1f 1-1.5 %.1f 1.5+ %.1f | MLB %.1f ours %.1f x%.2f'%(n,pct(t),*[1000*d.pw[(t>=lo)&(t<hi)].sum()/NO for lo,hi in ((0,.55),(.55,.65),(.65,.8),(.8,1),(1,1.5),(1.5,99))],1000*M.pw[M.kind==i].sum()/NM,1000*d.pw.sum()/NO,(d.pw.sum()/NO)/(M.pw[M.kind==i].sum()/NM)))
print('  of his balls, caught in the air (no ground path): %.1f of 1,000; his spot: across sd %.1f, from home sd %.1f'%(1000*o.pw[(W[:,0]==-2)].sum()/NO,o.px.std(),o.py.std()))
print('\n3. soft chops by who touches first and where met, of 1,000 low balls: MLB / ours'); MA=['P','C','1B','2B','3B','SS','out']
z=o[o.kind==3].copy(); z['m']=np.where(z.by,0,np.minimum(z.who,6)).astype(int); z['z']=zone(z.mx,z.my); y=M[(M.kind==3)&(M.man>0)].copy(); y['m']=np.minimum(y.man-1,6); y['z']=zone(y.x,y.yy)
print('%-8s'%''+''.join('%14s'%s for s in MA))
for i,n in enumerate(ZN+['all']): f=lambda d,N:[1000*((d.m==j)&((d.z==i)|(i==3))).sum()/N for j in range(7)]; print('%-8s'%n+''.join('%14s'%('%.1f/%.1f'%v) for v in zip(f(y,NM),f(z,NO))))
q=z[z.m>0]; own=T[q.index.values,-1]; has=W[q.index.values,-1]==0; print('  ours that another man has (%.1f of 1,000): the pitcher could have it himself on %.0f of 100, later by (10th 50th 90th) %s s; by man, of 1,000: %s'%(1000*len(q)/NO,100*has.mean(),pct((own-q.mt.values)[has]),' '.join('%s %.1f'%(MA[j],1000*(has&(q.m.values==j)).sum()/NO) for j in range(1,6))))
print('  distance from home where met, feet (10th 50th 90th): pitcher MLB %s ours %s; third MLB %s ours %s; catcher MLB %s ours %s'%tuple(v for j in (0,4,1) for v in (pct(np.hypot(y.x,y.yy)[(y.m==j)&y.x.notna()],f='%.0f'),pct(np.hypot(z.mx,z.my)[(z.m==j)&(z.mt>0)],f='%.0f'))))
