# 7b2f17 (681), part 3's extra reads: where his hits and errors of 1,000 low balls lie by class, on paper with the chops fitted too; his own double plays; who had the ball on his hits.   python3 -I -W ignore more17.py
import sys,io,contextlib; sys.argv=['x','t3z','t1c']
exec(open('fit17.py').read().split("if __name__=='__main__'")[0])
CL=(('hard, no chop',1,0),('hard chop',1,1),('soft, no chop',0,0),('soft chop',0,1)); M=mlb17(); NM=(M.la<10).sum(); q=M[(M.man==1)&(M.la<10)].copy(); q['chop']=q.la<-15; q['s']=q.hit|q.err; q['w']=1.
def row(nm,d,n): print('  %-26s %s'%(nm,' | '.join('%s %.2f'%(c,1000*(d.w*d.s)[((d.ev>=85)==h)&(d.chop==k)].sum()/n) for c,h,k in CL)+' | all %.2f'%(1000*(d.w*d.s).sum()/n)))
print('hits and errors off balls he touches first, of 1,000 low balls'); row('MLB',q,NM)
for a in ('t1c','t3e'): d,n=mine(a); row(a,d,n)
def onpaper(at,tm):
    setup(True); f=np.minimum(.9,at*np.exp(EV*(P.ev.values-90)/10)*hands); e=np.maximum(0,tm*EXP[None,:]-sl[:,None]); s=(1/(1+np.exp(np.clip((m1[:,None]-e)/SD,-40,40)))).mean(1); s0=1/(1+np.exp(np.clip(m1/SD,-40,40))); z=t.copy(); z['s']=z.s.astype(float); z.loc[P.index,'s']=(1-f)*s0+f*s; return z
row('paper .868 2.10 (t3)',onpaper(.868,2.10),nl); row('paper .709 1.89 (chops in)',onpaper(.709,1.89),nl)
exec(open('../r24-07b2f16/read16.py').read().split("def line")[0].split("import sys;")[1].split("\n",1)[1])
B=mlball(); B=B[B.h2f.notna()&(B.la<10)&B.on1&(B.outs<2)&(B.man==1)]; print('double plays of 100 low balls he touched first, man on first, under two out (error): MLB %.1f (%.1f) of %d'%cell(B,'dp'))
for a in ('hb3','t1c','t3e'):
    o=ours(a); o['dp']=(o.code==5)&(o.g==1); d=touch(o); d=d[(d.man==1)&(d.bases.astype(int)%2==1)&(d.outs<2)]; print('  %-4s %.1f (%.1f) of %d'%(a,*cell(d,'dp')))
print('infield hits by sprint speed, 10+ degrees left at MLB\'s: see more.txt')
