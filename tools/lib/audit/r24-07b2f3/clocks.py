# 7b2f3 (559): how late ours must be (+: ours has the ball back too soon) at second base for low balls (under 14), two clocks: MLB's own batters on the same balls, and Savant's estimate for the play (from its tracked distances; the turn isn't in it). By direction (left lines .. right lines) and exit speed.   python3 -W ignore clocks.py ARM ..     (toss.sh with SX=1 for the second)
import sys,os,shutil; N=sys.argv[1:]; sys.argv=['x']; HD=os.path.dirname(os.path.abspath(__file__)); H=HD+'/../r24-07b2h-ground'
src=open(H+'/out.py').read().split("D={n:get(n)")[0].split("N=sys.argv[1:]")[1]; src=src[src.index("sys.path.insert"):]; sys.path.insert(0,HD+'/../r24-07b2f2-turn'); src=src.replace("os.path.dirname(os.path.abspath(__file__))","H"); exec(src)
B=((-47,-42),(-42,-38),(-38,-32),(-32,-24),(-24,-12),(-12,12),(12,24),(24,32),(32,38),(38,42),(42,47)); c=lambda z:'%+5.2f(%.2f)'%z if z[0]==z[0] and abs(z[0])<2.9 else '    .      '
print('direction           '+' '.join('%4d,%-6d'%b for b in B))
for n in N:
    l=get(n)[0]; l=l[l.b==0]
    for t,e in (('all',(60,125)),('75-90',(75,90)),('90-100',(90,100)),('100 up',(100,125))): q=l[(l.ev>=e[0])&(l.ev<e[1])]; print('%-6s batters %-6s'%(n,t)+' '.join(c(Z.late(q[(q.p>=a)&(q.p<b)])[:2]) for a,b in B))
    if not os.path.exists('/root/w/t/sx-%s.f32'%n): continue
    d=side('sx-'+n,'b2',lambda d:d); d=d[(d.low==1)&(d.ev>=60)&(d.y<2026)]
    if 1:
        o=[]
        for a,b in B:
            x=d[(d.p>=a)&(d.p<b)]; m=clock(x,'b2',SP); m0=clock(x,'b2',(30.,120.,0.,0.)); g=np.isfinite(m)
            z=late(x[g],'b2',m0[g],x.pp.values[g]); w=late(x[g],'b2',m[g],x.tr.values[g]); o.append((c(z[:2]),c(w[:2])))
        print('%-6s Savant\'s estimate, no turn  '%n[:6]+' '.join(q[0] for q in o)); print('%-6s its plays, as they went, turn'%n[:6]+' '.join(q[1] for q in o))
