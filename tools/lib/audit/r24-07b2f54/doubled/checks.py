# 7b2f54 (742): the five checks.   python3 -I -W ignore checks.py 1 | 2 | 3 | 4 | 5
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib54d import *
K=sys.argv[1]; T=say('check%s.txt'%K); A=rows(); m=low(A); f,s2=m[m.st==1],m[m.st==2]; B=lambda d,i:d[(d.tc>=BANDS[i][1])&(d.tc<BANDS[i][2])]
CUT=json.load(open(HD+'/cuts.json')); AT=(('2 or fewer',0,3),('3 to 14',3,15),('15 or more',15,999)); SP=(('under 75',0,75),('75 to 90',75,90),('90 up',90,999)); by=lambda d,c_,lo,hi:d[(d[c_]>=lo)&(d[c_]<hi)]
if K=='1':
    def block(n,d):
        F,t,r,o=d[d.full],d[d.two],d[~d.full&~d.two],d[~d.full]; T('%-11s full %s | two strikes %s | rest %s | not full %s | full less not full %s'%(n,c(F,'db1'),c(t,'db1'),c(r,'db1'),c(o,'db1'),g(F,o,'db1')))
        q=[by(o,'sb1',a,b) for _,a,b in AT]; T('   not full, by tries: '+' | '.join(w[0]+' '+c(z,'db1') for w,z in zip(AT,q))+' | most less fewest '+g(q[2],q[0],'db1')); return F,o
    F,o=block('all',f); T('FULL COUNT share: '+c(f,'full')); x,e=[float(v) for v in re.match(r'([-+\d.]+) \(([\d.]+)',g(F,o,'db1')).groups()]; w=len(F)/len(f); T('WORTH of going runners, of 100 catches: %.1f (%.1f)'%(x*w,e*w))
    T('full count by tries: '+' | '.join(n+' '+c(by(F,'sb1',a,b),'db1') for n,a,b in AT))
    for i in range(3): block(BANDS[i][0],B(f,i))
    T('FLOOR (not full, 2 tries or fewer, over 1.2 s): '+c(by(B(f[~f.full],2),'sb1',0,3),'db1'))
if K=='2':
    for st,d,k in ((1,f,'db1'),(2,s2,'db2')):
        for i in (2,1):
            z=B(d[~d.full],i); a,b=CUT['%d-%d'%(st,i)]; q=[by(z,'ev',lo,hi) for _,lo,hi in SP]; h=[by(z,'ft',lo,hi) for lo,hi in ((-1,a),(a,b),(b,9999))]; M=[v[v.who.isin(MID)] for v in h]
            T('state %d, %s: all %s'%(st,BANDS[i][0],c(z,k))); T('   speed: '+' | '.join(w[0]+' '+c(v,k) for w,v in zip(SP,q))+' | soft less hard '+g(q[0],q[2],k)); T('   feet (%g, %g): '%(a,b)+' | '.join(n+' '+c(v,k) for n,v in zip(('near','middle','far'),h))+' | far less near '+g(h[2],h[0],k)); T('   second and short only: '+' | '.join(n+' '+c(v,k) for n,v in zip(('near','middle','far'),M))+' | far less near '+g(M[2],M[0],k))
if K=='3':
    T('words, catches in the whole table (all launches, all fielders; %d): '%len(A)+', '.join('%s %d'%(w,A['w%d'%i].sum()) for i,w in enumerate(CATCH) if A['w%d'%i].sum())+' | any %d | softly %d sharply %d'%(A.word.sum(),A.soft.sum(),A.hard.sum())); T('low catches with a listed word: %d of %d'%(m.word.sum(),len(m)))
    for st,d,k in ((1,f,'db1'),(2,s2,'db2')):
        for i in (None,0,1,2):
            z=d if i is None else B(d,i); T('state %d, %-10s word %s | none %s | gap %s || softly %s | neither %s | sharply %s | softly less sharply %s'%(st,'all' if i is None else BANDS[i][0],c(z[z.word],k),c(z[~z.word],k),g(z[z.word],z[~z.word],k),c(z[z.soft],k),c(z[~z.soft&~z.hard],k),c(z[z.hard],k),g(z[z.soft],z[z.hard],k)))
if K=='4':
    m=m.copy(); own=(m.men==1)|((m.men>1)&(m['last']==m.who)); m['own']=m.db1&own; m['thr']=m.db1&~own; m['oth']=(m.db2|m.db3)&~m.db1; m['none']=~(m.db1|m.db2|m.db3); m['o2']=m.db2
    for p,n in ((3,'first baseman'),(1,'pitcher')):
        z={s:m[(m.who==p)&(m.st==s)] for s in (1,5,3,7)}
        for s,w in ((1,'first only'),(5,'first and third'),(3,'first and second'),(7,'full')): T('%-14s%-17s first by own foot %s | by a throw %s | another base %s | nobody %s'%(n,w,c(z[s],'own'),c(z[s],'thr'),c(z[s],'oth'),c(z[s],'none')))
        for w,b in (('first and second',z[3]),('second taken (both)',pd.concat([z[3],z[7]]))):
            a=z[1]; k='own' if p==3 else 'thr'; x,y=sh(a,k),sh(b,k); u=sh(b,'o2'); e=lambda v,n:v[1]; rem=x[0]-y[0]-u[0]; er=(x[1]**2+y[1]**2+u[1]**2)**.5; T('   %s: %s falls %.1f to %.1f (gap %s); outs at second %s; left over %+.1f (%.1f)'%(w,k,x[0],y[0],g(a,b,k),c(b,'o2'),rem,er))
if K=='5':
    for n,d,k,v in (('first only, under 1.0 s, not full',f[(f.tc<1)&~f.full],'db1','v1'),('second only, over 1.2 s',B(s2,2),'db2','v2')):
        y=d[d[v].notna()]; x=y[v]-y[v].mean(); D=y[k]*1.; r=D-D.mean(); b=100*(x*D).sum()/(x*x).sum(); r=r-x*b/100; e=100*((x*x*r*r).sum())**.5/(x*x).sum()
        yr=[(lambda w:100*((w[v]-w[v].mean())*w[k]).sum()/((w[v]-w[v].mean())**2).sum())(w) for _,w in y.groupby('y')]; e=max(e,np.std(yr,ddof=1)/3**.5); T('SPEED %s: %+.2f (%.2f) of 100 a ft/s; years %s; %d catches, rate %.1f'%(n,b,e,f0(yr),len(y),100*D.mean()))
    o=A[A.who.isin((7,8,9))&(A.la<25)&(A.ft>=150)&(A.ft<220)]; T('OUTFIELD under 25 degrees, 150 to 220 ft: first only %s | second only %s'%(c(o[o.st==1],'db1'),c(o[o.st==2],'db2')))
    for n,z in (('any state with third taken',m[m.on3&(m.outs==1)]),('third only',m[(m.st==4)&(m.outs==1)])): a,b,d=z[z['diff']<=2],z[z['diff']==3],z[z['diff']>=4]; T('THIRD, one out, %s: within 2 runs %s | 3 %s | 4 or more %s | close less far %s'%(n,c(a,'db3'),c(b,'db3'),c(d,'db3'),g(a,d,'db3')))
