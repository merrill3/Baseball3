# 7b2f14 (675), part 3: the size of what is missing, on paper. Written after parts 1 and 2 were read: it adds reading (c), which counts only so many of the balls that got by a glove as touched as MLB has (first touch less who ended with it).   python3 -I -W ignore part3.py
import sys; sys.path.insert(0,'.'); exec(open('read14.py').read()); O={a:ours(a) for a in ('hb3','shut')}; EV=('u75','75','85','95','105')
KO=1000*M['all'][0]/NLOW*M['all'][1]/100-61.3; F={a:KO/(1000*(o.hit&(o.man==0)&(o.past>=0)).mean()) for a,o in O.items()}
print('balls knocked on into the outfield for hits, of 1,000 low balls: MLB %.1f (first touch less ended with); ours that got by a glove: %s; share counted as touched in (c): %s'%(KO,' '.join('%s %.1f'%(a,KO/F[a]) for a in O),' '.join('%s %.2f'%z for z in F.items())))
def rate(o,f,r,d=None):   # hits of 100 balls first touched, sel d on cell f(o,man), reading r
    a=f(o,'man'); b=f(o,'manb'); w={'a':0,'b':1,'c':F[o.attrs['arm']]}[r]
    only=b&(o.past>=0)&(o.man==0); lo=a|(b&~only); 
    n=a.sum()+w*only.sum(); h=(a&o.hit).sum()+w*(only&o.hit).sum(); return 100*h/n,n
for a,o in O.items(): o.attrs['arm']=a
mix=lambda ks:(sum(M[k][0] for k in ks),sum(M[k][0]*M[k][1] for k in ks)/sum(M[k][0] for k in ks))
def line(name,n,slow,allm,fast,cs,ca,cf):
    for a,o in O.items():
        t=''
        for r in 'abc':
            s,ns=rate(o,cs,r); al,na=rate(o,ca,r); w=n/NLOW; es=np.hypot(se(*slow[::-1]),se(s,ns)); ea=np.hypot(se(*allm[::-1]),se(al,na)); g=s-slow[1]; h=al-allm[1]
            t+=' | (%s) floor %+5.1f (%.1f) = %+5.2f; above it %+5.2f; all %+5.2f (%.2f)'%(r,g,es,10*w*g,10*w*(h-g),10*w*h,10*w*ea)
            if cf: x,nf=rate(o,cf,r); t+='; race %+.1f'%(x-s-fast[1]+slow[1])
            Z[a,r]=Z.get((a,r),np.zeros(3))+10*w*np.array([g,h-g,h])
        print('  %-8s %-4s%s'%(name,a,t))
print('floor: slow runners\' gap, hits of 100, then of 1,000 low balls if every runner is short by it; above it: the rest of the gap of all runners; race: fast less slow, ours less MLB, of 100')
print('NOT A CHOP, by exit speed'); Z={}
for e in EV:
    ks=['%s, %s'%(e,s) for s in ('slow','mid','fast')]; al=mix(ks); f=lambda s:(lambda o,m:sel(o,'%s, %s'%(e,s),m)); g=lambda o,m:(o[m]>0)&(o.e==e)&(o.ls!='chop')
    line(e,al[0],M[ks[0]][:2],al,M[ks[2]][:2],f('slow'),g,f('fast'))
for k,v in Z.items(): print('  sum %s (%s): floor %+.1f, above it %+.1f, all %+.1f'%(*k,*v))
print('HARD, NOT A CHOP, by the man'); Z={}
for p in (1,3,4,5,6): line('man %d'%p,M['man %d, 85 up, not a chop'%p][0],M['man %d, 85 up, not a chop, slow runner'%p][:2],M['man %d, 85 up, not a chop'%p][:2],None,lambda o,m:sel(o,'man %d, 85 up, not a chop, slow runner'%p,m),lambda o,m:sel(o,'man %d, 85 up, not a chop'%p,m),None)
for k,v in Z.items(): print('  sum %s (%s): floor %+.1f, above it %+.1f, all %+.1f'%(*k,*v))
print('CHOPS, all runners, of 1,000 low balls: '+'; '.join('%s %s'%(n,' '.join('%s %s'%(a,' '.join('(%s) %+.2f'%(r,10*M[n][0]/NLOW*(rate(o,lambda o,m:sel(o,n,m),r)[0]-M[n][1])) for r in 'abc')) for a,o in O.items())) for n in ('soft chop','hard chop','man 5 soft chop','man 6 soft chop','man 3 soft chop','man 4 soft chop')))
print('\nWHO ENDED WITH IT (no doubt about touches), of 1,000 low balls: MLB and hb3 on MLB\'s mix from 667 (ways12-hb3.txt); shut = hb3 on the mix + (shut less hb3 as they fall): out, hit, through')
T={}
for l in open('../r24-07b2f13/out/ways12-hb3.txt'):
    m=re.match(r'  (<75|75-85|85-95|95-105|105\+|all)\s+[\d.]+ \|\s+([\d.]+)\s+([\d.]+)\s+([\d.]+) \|\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+) \|',l)
    if m and m[1] not in T: T[m[1]]=np.array([float(x) for x in m.groups()[1:]])
w3=lambda o,q:1000*np.array([((o.man>0)&~o.hit&q).mean(),((o.man>0)&o.hit&q).mean(),((o.man==0)&q).mean()])
SH=np.zeros(3)
for n,e in list(zip(('<75','75-85','85-95','95-105','105+'),EV))+[('all',None)]:
    m,h=T[n][:3],np.array([T[n][3],T[n][4]+T[n][5],T[n][6]]); q=[(o.e==e) if e else np.ones(len(o),bool) for o in O.values()]; x=[w3(o,k) for o,k in zip(O.values(),q)]; tot=[v.sum() for v in x]; c=x[1]*tot[0]/tot[1]-x[0]; y=h+c*h.sum()/tot[0]; er=1000*np.sqrt((x[1]/1000)*(1-x[1]/1000)/len(O['shut'])+(x[0]/1000)*(1-x[0]/1000)/len(O['hb3'])+(m/1000)*(1-m/1000)/NLOW)
    if e: SH+=y-m
    print('  %-6s MLB %6.1f %5.1f %5.1f | hb3 less MLB %+5.1f %+5.1f %+5.1f | shut less MLB %+5.1f %+5.1f %+5.1f (%.1f %.1f %.1f) | short of hits, of 100 balls the infield ends with in shut: %.1f'%(n,*m,*(h-m),*(y-m),*er,100*(m-y)[1]/(y[0]+y[1])))
print('  sum of the five speeds, shut less MLB: %+.1f %+.1f %+.1f'%tuple(SH))
