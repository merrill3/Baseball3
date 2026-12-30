# 7b2f29 (698), part 3 items 1 and 2: t7 beside t6 and MLB with its years.   python3 -I -W ignore read29.py t6 t7
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib29 import *
D=[(a,)+both29(a) for a in sys.argv[1:]]; m=D[0][1]
def line(n,qm,xm,qo,xo,k=1.,w='w'):
    a=rM(m,qm,xm); s='%-26s MLB %.1f (%s)'%(n,k*a[0],' '.join('%.1f'%(k*v) for v in a[2]))
    for arm,_,o in D:
        b=rO(o,qo(o),(xo(o)*1.).values,o[w].values); d=b[0]-a[0]; e=np.hypot(a[1],b[1]); s+=' | %s %.1f %+.1f (%.1f)%s'%(arm,k*b[0],k*d,k*e,'*' if abs(d)>2*e else '')
    print(s)
al=slice(None); ALL=lambda o:np.ones(len(o),bool); h=lambda d:d.P&d.hit
def th(n,f,g=None,w='w'): line(n,al,lambda d:f(d)*1.,ALL,g or f,10.,w)
def hu(n,c,x=HE): line(n,c(m),x,lambda o:c(o).values,x)
print('* past two errors\nPINNED: hits and errors of 100 had')
for l,s in SIX: hu('  %s %s'%(LS[l],('<70','70+')[s]),lambda d:d.P&(d.lb==l)&(d.s2==s))
th('  his fielding errors, 1,000',lambda d:d.P&d.err&d.fe,lambda o:o.P&o.err&~o.wild)
def lv(n,mm,c):
    N,cc,ou,hi,er=mm; s='%-14s MLB caught %.1f outs %.1f hits %.1f err %.1f (n %d)'%(n,cc,ou,hi,er,N)
    for arm,_,o in D:
        q=(o.P&(o.lb==3)&(o.ev>=70)&c(o)).values; f=lambda x:rO(o,q,(x*1.).values,o.w.values); a=f(o.air); dq=(~o.P&(o.drop_p>0)&(o.lb==3)&(o.ev>=70)&c(o)).values; s+=' | %s %.1f (%.1f; %s) %.1f %.1f %.1f, got by %.0f a 100'%(arm,a[0],np.hypot(a[1],100*np.sqrt(cc/100*(1-cc/100)/N)),' '.join('%.0f'%v for v in a[2]),f((~o.hit&~o.err&(o.air==0)))[0],f(o.hit)[0],f(o.err)[0],100*o.w.values[dq].sum()/o.w.values[q].sum())
    print(s)
print('LEVEL BALLS 70 up, of 100 (the first line caught is pinned)'); lv('0 to 10',AIR['all'],lambda o:o.ev>0)
for i,s,*r in AIR['b']: lv('%s %s'%(('0-5','5-10')[i],('','70-90','90+')[s]),r,lambda o:((o.la>=5)==bool(i))&(o.s3==s))
print('UNFITTED: his hits of 1,000 low balls')
for i in range(7): th('  '+ES[i],lambda d:h(d)&(d.es==i))
for i in range(4): th('  '+LS[i],lambda d:h(d)&(d.lb==i))
print('hits and errors of 100 had')
for l in range(4):
    for s in ((1,2) if l<3 else (0,1,2)): hu('  %s %s'%(LS[l],('<70','70-90','90+')[s]),lambda d:d.P&(d.lb==l)&(d.s3==s))
hu('  guard: under 60 mph',lambda d:d.P&(d.ev<60)); th('throwing errors, 1,000',lambda d:d.P&d.err&(d.te|d.ue),lambda o:o.P&o.err&o.wild)
for w,t in (('w','by the bat'),('wf',"693's weights")):
    print('HIS ROW,',t)
    for n,f in (('had',lambda d:d.P),('hits',h),('errors',lambda d:d.P&d.err),('outs',lambda d:d.P&~d.hit&~d.err)): th('  '+n,f,w=w)
