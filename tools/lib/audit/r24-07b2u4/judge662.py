# 7b2u4: the verdict (rows, rule, 614's rows).   python3 -W ignore judge662.py DIR ARM FEET SAVED614.json SEED ..      (ARM beside hbfw2 on the same seeds; the rule's numbers rule662.json, told ranges told662.json)
import sys,re; from lib662 import *
NOT=['foot','spread','share','out third 1','out third 2','out third 3','second all','second outs of 100 tries','tries 10','tries 50','tries 90']+['x21 (%d, %d)'%(i,j) for i in range(3) for j in range(7)]
FITTED=[' '.join(k) for k in CELLS]+['gain third 1','gain third 2','gain third 3','habit','tries third 1','tries third 2','tries third 3']
FLOOR={'tries 10':.15}    # MLB's 10th runner never tried in any redraw, so its error is 0: a floor, about a third of one try over a middling runner's season
OWN=['first out at third, on 12','first out at third, on 123','first out at home, on 123','on 12: double plays','on 123: double plays','on 1: double plays','infield']; FREE=('all: runner only','errors')
def target(): m={' '.join(map(str,k)):v[:2] for k,v in mlbcells().items()}; m.update(mlbrows()); return m
def names614():
    g={}; exec('import numpy as np,pandas as pd\n'+re.search(r'(?ms)^u=lambda.*?(?=^def t\()',open(H+'/../r24-07b2q2/gates.py').read()).group(0),g); exec(re.search(r'(?m)^rows=.*$',open(H+'/../r24-07b2y2/g11.py').read()).group(0),g); return [n for n,_ in g['rows']]
def load614(f):
    d=pd.read_json(f)
    for i in (1,2): d.loc['K%d share'%i]=100*d.loc['K%d out'%i].astype(float)/d.loc['K%d tried'%i].astype(float)
    return d
def null614(SV,N=20000):      # 659a's rule on 614's rows (four past two, none past three, the choice's own at three): how often a lever that does nothing passes
    sd=json.load(open(H+'/../r24-07b2u2/sd614.json')); ro=[n for n in names614() if n not in FREE]; Z=[]
    for f in SV:
        d=load614(f).loc[ro].astype(float)
        for a in {re.sub(r'-\d+$','',c) for c in d.columns}: x=d[[c for c in d.columns if re.sub(r'-\d+$','',c)==a]].values; Z.append((x-x.mean(1,keepdims=True))*(x.shape[1]/(x.shape[1]-1))**.5)
    Z=np.hstack(Z); n=Z.shape[1]; s=np.array([sd[r] for r in ro]); rng=np.random.default_rng(662); ok=0
    for _ in range(N): i=rng.permutation(n)[:8]; a,b=Z[:,i[:4]],Z[:,i[4:]]; q=a-b; e=np.maximum.reduce([q.std(1,ddof=1)/2,np.sqrt((a.var(1,ddof=1)+b.var(1,ddof=1))/4),s/2**.5]); z=np.abs(q.mean(1))/e; ok+=(z>2).sum()<=4 and (z>3).sum()==0
    print('614\'s %d rows as 659a set them (four past two, none past three): a lever that does nothing passes %.1f of 100 (%d build seasons)'%(len(ro),100*ok/N,n)); return ok/N
def judge614(f,A,S):
    d=load614(f); sd=json.load(open(H+'/../r24-07b2u2/sd614.json')); z={}; print('\n614\'S ROWS: %s, hbfw2, the difference (error of the pair), errors off; by seed'%A)
    for n in names614():
        a,b=[np.array([d.loc[n,'%s-%d'%(x,s)] for s in S],float) for x in (A,'hbfw2')]; q=a-b; e=max(q.std(ddof=1)/len(S)**.5,((a.var(ddof=1)+b.var(ddof=1))/len(S))**.5,sd.get(n,0)*(2/len(S))**.5); w=abs(q.mean())/max(e,1e-12)
        if n not in FREE: z[n]=w
        print('  %-34s %7.3f %7.3f  %+.3f (%.3f)  %.1f %s  %s'%(n+(' [own]' if n in OWN else ''),a.mean(),b.mean(),q.mean(),e,w,'read' if n in FREE else '***' if w>3 else '**' if w>2 else '',' '.join('%+.2f'%v for v in q)))
    p2=[n for n in z if z[n]>2]; p3=[n for n in z if z[n]>3]; ok=len(p2)<=4 and not p3; print('  %d rows: past two errors %d (%s), past three %d (%s); the choice\'s own past two %d: %s'%(len(z),len(p2),', '.join(p2) or 'none',len(p3),', '.join(p3) or 'none',sum(n in OWN for n in p2),'PASS' if ok else 'MISS'))
    x=[np.array([d.loc['runs','%s-%d'%(q,s)] for s in S],float) for q in (A,'hbfw2')]; q=x[0]-x[1]; print('  runs a team-game: %.3f, hbfw2 %.3f, difference %+.3f (%.3f)'%(x[0].mean(),x[1].mean(),q.mean(),q.std(ddof=1)/len(S)**.5)); return ok
def tell(keys,M,r,told,n2,n3,name):
    z={}; i=0; print('\n%s\n  %-26s | MLB (error) | ours (error) | errors off | our seasons | told'%(name,'row'))
    for k in keys:
        m,o=M[k],r[k]; e=(m[1]**2+o[1]**2+FLOOR.get(k,0)**2)**.5; z[k]=(o[0]-m[0])/e; t=told.get(k); h=t and t[0]<=o[0]<=t[1]; i+=bool(h); lab=k if k[:3]!='x21' else 'second, %s out, %s'%(k[5],SC[int(k[8])]); print('  %-26s | %6.2f (%.2f) | %6.2f (%.2f) | %+4.1f %-4s | %.2f to %.2f | %s'%(lab,*m,o[0],o[1],z[k],'MISS' if abs(z[k])>2 else 'pass',min(o[2]),max(o[2]),'%.2f to %.2f%s'%(*t,'' if h else ' OUT') if t else '-'))
    p2=[k for k in z if abs(z[k])>2]; p3=[k for k in z if abs(z[k])>3]; ok=len(p2)<=n2 and len(p3)<=n3; print('  %d rows: past two errors %d (allowed %d), past three %d (allowed %d: %s); inside the told range %d: %s'%(len(z),len(p2),n2,len(p3),n3,', '.join(p3) or 'none',i,'PASS' if ok else 'MISS')); return ok
def mlbread():      # 659's read rows, MLB's side as printed: {(section, row): (value, error)}
    r={}; sec=''
    for l in open(H+'/../r24-07b2u2/out/read.txt').read().split('READ, NOT JUDGED')[1].split('\n'):
        m=re.match(r'  (.*?) +MLB'+NUM,l)
        if m: r[sec,m[1].strip()]=(float(m[2]),float(m[3]))
        elif l and l[0]!=' ': sec=l.strip()
    return r
def read(o,B,r,S):
    R=mlbread(); X={}
    for n,d in (('O',o),('B',B)):
        q=np.quantile(d['C'][d['C'].base==1].v.dropna(),[.2,.4,.6,.8]); X[n]={k:d[k].assign(fifth=np.where(d[k].v.isna(),0,np.digitize(d[k].v,q)+1)) for k in ('C','T')}
    def line(sec,lab,f,col='tr'):
        t=lambda n:(lambda d:rate(d.y[f(d)],d[col][f(d)],S))(X[n]['C' if col=='tr' else 'T']); a,b,h=R[sec,lab],t('O'),t('B'); z=(b[0]-a[0])/np.hypot(a[1],b[1]); print('  %-24s MLB %6.2f (%.2f) | ours %6.2f (%.2f) | %+5.1f %-3s | %.2f to %.2f | hbfw2 %.2f'%(lab,*a,b[0],b[1],z,'***' if abs(z)>3 else '**' if abs(z)>2 else '',min(b[2]),max(b[2]),h[0]))
    print('\nREAD, NOT JUDGED (hbfw2 on the same seeds last)'); print('third, tries of 100 chances, by score (all and outs, hands: above, fitted)'); [line('third by score','7th on, '+SC[j],lambda d,j=j:(d.base==2)&(d.sc==j)&(d.late==1)) for j in range(7)]; line('third by score','third in all',lambda d:d.base==2)
    for b,n in ((1,'second'),(2,'third')): s=n+" by the runner's speed, own fifths (of chances of second)"; print(n+', tries by the runner\'s speed, fifths'); [line(s,'fifth %d'%i,lambda d,i=i,b=b:(d.base==b)&(d.fifth==i)) for i in range(1,6)]
    for b,n in ((1,'second'),(2,'third')): s='outs of 100 tries of '+n; print(s); line(s,'all',lambda d:d.base==b,'out'); [line(s,'%d out'%i,lambda d,i=i:(d.base==b)&(d.outs==i),'out') for i in range(3)]; [line(s,SC[j],lambda d,j=j:(d.base==b)&(d.sc==j),'out') for j in range(7)]; [line(s,'fifth %d'%i,lambda d,i=i:(d.base==b)&(d.fifth==i),'out') for i in range(1,6)]
    s='first and third, second base'; print(s); line(s,'tried of 100 chances',lambda d:(d.base==1)&(d.occ==5)); line(s,'outs of 100 tries',lambda d:(d.base==1)&(d.occ==5),'out')
    print('men caught by thirds of gain, the same tries, low to high: MLB 24.8 20.6 15.5; ours '+' '.join('%.1f'%r['gain third %d'%i][0] for i in (1,2,3))); print('tries of second, 10th, 50th, 90th of 100 chances (MLB: runners of 60 chances .5 5.4 19.0; clubs 5.2 7.8 11.3)')
    for n,l in (('O','ours'),('B','hbfw2')):
        d=X[n]['C']; d=d[d.base==1]
        for lab,k,m in (('runners of 60 chances','who',60),('clubs','club',0)): g=d.groupby(['y',k]).tr.agg(['size','mean']); g=100*g['mean'][g['size']>=m]; print('  %-6s %-22s %s [%d]'%(l,lab,' '.join('%.1f'%v for v in np.percentile(g,[10,50,90])),len(g)))
    print('steals and men caught a season, every try (MLB second 3850: 3014, 836; third 526: 425, 101)')
    for l,d in (('ours',o),('hbfw2',B)):
        for b in (1,2): u=d['Tall'][d['Tall'].base==b]; g=u.groupby('y').out.agg(['size','sum']); print('  %-6s %-7s tries %.0f, steals %.0f, caught %.0f | tries by season %s'%(l,('second','third')[b-1],g['size'].mean(),(g['size']-g['sum']).mean(),g['sum'].mean(),' '.join(map(str,g['size']))))
if __name__=='__main__':
    D,A,feet,SV=sys.argv[1:5]; S=[int(x) for x in sys.argv[5:]]; f=json.load(open(H+'/rule662.json')); t=H+'/told662.json'; told=json.load(open(t)) if os.path.exists(t) else {}; M=target(); o=ours(D,A,S); B=ours(D,'hbfw2',S)
    r={' '.join(map(str,k)):v for k,v in cells(o).items()}; r.update(reader(o,float(feet))); print('THE VERDICT: %s, seeds %s'%(A,' '.join(map(str,S))))
    a=tell(NOT,M,r,told,f['not2'],f['not3'],'NOT FITTED: the real test'); b=tell(FITTED,M,r,told,f['fit2'],f['fit3'],'FITTED: inputs read back, no proof of the form'); c=judge614(SV,A,S); print('\nSHEET: %s (not fitted %s, fitted %s, 614\'s rows %s)'%('YES' if a and b and c else 'NO',*['pass' if q else 'MISS' for q in (a,b,c)])); print('  release, spread between runners beyond speed: MLB .93, ours %.2f'%r['release'][0])
    read(o,B,r,S)
