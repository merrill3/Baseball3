# 7b2u2 part 4: the verdict and the read rows.   python3 -W ignore judge659.py DIR ARM SAVED.json SEED ..       (SAVED: read614.py's SAVE for ARM beside hbfw2 on the same seeds; told659.json holds what was told)
#   Judged: 24 fitted cells (inputs read back), tries of second in all, outs of 100 tries of second (against today's 20.4, one error 1.0): three or fewer of the 26 past two errors, none past three.
#   614's 37 rows, ARM less hbfw2 on the same seeds in errors of the pair (7b2y2's g11.py): four or fewer past two, none past three, none of the choice's own past two.
#   A row's error: the pair's own scatter or the build seasons' (sd614.json, null614.py), the larger. Counted 650b's way too (the pair's own scatter alone), and both verdicts are printed.
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib659 import *
D,A,SV=sys.argv[1:4]; S=[int(x) for x in sys.argv[4:]]; told=json.load(open(H+'/told659.json')) if os.path.exists(H+'/told659.json') else {}
def rows614():
    d=pd.read_json(SV); d.columns=[str(c) for c in d.columns]; src=open(H+'/../r24-07b2y2/g11.py').read(); import re; g={}
    gs=open(H+'/../r24-07b2q2/gates.py').read(); exec('import numpy as np,pandas as pd\n'+re.search(r'(?ms)^u=lambda.*?(?=^def t\()',gs).group(0),g); L=re.search(r'(?m)^rows=.*$',src).group(0); exec(L,g)
    for i in (1,2):
        for c in list(d.columns): d.loc['K%d share'%i,c]=100*d.loc['K%d out'%i,c]/d.loc['K%d tried'%i,c]
    own={'first out at third, on 12','first out at third, on 123','first out at home, on 123','on 12: double plays','on 123: double plays','on 1: double plays','infield'}; r=[]; r0=[]; sd=json.load(open(H+'/sd614.json'))
    print('\n614\'S ROWS: %s, hbfw2, the difference (error of the pair), errors off; by seed'%A)
    for n,_ in g['rows']:
        a,b=[np.array([d.loc[n,'%s-%d'%(x,s)] for s in S],float) for x in (A,'hbfw2')]; q=a-b; e0=max(q.std(ddof=1)/len(S)**.5,((a.var(ddof=1)+b.var(ddof=1))/len(S))**.5); e=max(e0,sd.get(n,0)*(2/len(S))**.5); z=abs(q.mean())/max(e,1e-12); z0=abs(q.mean())/max(e0,1e-12); free=n in ('all: runner only','errors')
        if not free: r.append((n,z,n in own)); r0.append((n,z0,n in own))
        print('  %-34s %7.3f %7.3f  %+.3f (%.3f)  %.1f (650b\'s way %.1f) %s  %s'%(n+(' [own]' if n in own else ''),a.mean(),b.mean(),q.mean(),e,z,z0,'read' if free else '***' if z>3 else '**' if z>2 else '',' '.join('%+.2f'%v for v in q)))
    v=[]
    for l,x in (('JUDGED',r),('650b\'s way',r0)):
        p2=[n for n,z,o in x if z>2]; p3=[n for n,z,o in x if z>3]; po=[n for n,z,o in x if z>2 and o]; v.append(len(p2)<=4 and not p3 and not po)
        print('  %s, %d rows: past two errors %d (%s), past three %d (%s), the choice\'s own %d (%s): %s'%(l,len(x),len(p2),', '.join(p2) or 'none',len(p3),', '.join(p3) or 'none',len(po),', '.join(po) or 'none','PASS' if v[-1] else 'MISS'))
    print('  no throw home with .12 s or less: %d'%sum(d.loc['home throws, .12 s or less','%s-%d'%(A,s)] for s in S)); x=[np.array([d.loc['runs','%s-%d'%(q,s)] for s in S],float) for q in (A,'hbfw2')]; q=x[0]-x[1]; return v,'runs a team-game: %.3f, hbfw2 %.3f, difference %+.3f (%.3f)'%(x[0].mean(),x[1].mean(),q.mean(),q.std(ddof=1)/len(S)**.5)
if __name__=='__main__':
    M,O,B=prep(mlb()),prep(ours(D,A,S)),prep(ours(D,'hbfw2',S)); fm,fo=fitted(M),fitted(O); q2=('second','all'); qo=('second','outs of 100 tries')
    print('THE VERDICT: %s, seeds %s. The first 24 cells are fitted: inputs read back, no proof of the form.'%(A,' '.join(map(str,S)))); z=show(fm,fo,FIT+[q2]); x=fo[qo]; z[qo]=(x[0]-20.4)/1.0
    print('  second  outs of 100 tries  | today 20.4 (1.0) | ours %.2f (%.2f) | off %+.1f errors | %s   (MLB %.1f, read)'%(x[0],x[1],z[qo],' '.join('%.1f'%v for v in x[2]),fm[qo][0]))
    p2=[k for k in z if abs(z[k])>2]; p3=[k for k in z if abs(z[k])>3]; ok=len(p2)<=3 and not p3; print('  26 cells: past two errors %d (%s), past three %d; of the 24 fitted, past two %d: %s'%(len(p2),', '.join(map(' '.join,p2)) or 'none',len(p3),sum(k in FIT for k in p2),'PASS' if ok else 'MISS'))
    if told:
        n=0; print('\nTOLD AND GOT, a range a row')
        for k in list(FIT)+[q2,qo]:
            lo,hi=told[' '.join(k)]; v=fo[k][0]; n+=lo<=v<=hi; print('  %-28s told %.2f to %.2f, got %.2f %s'%(' '.join(k),lo,hi,v,'' if lo<=v<=hi else 'OUT'))
        print('  inside: %d of 26'%n)
    ok6,runs=rows614(); print('\nSHEET: %s (counting 614\'s rows 650b\'s way: %s)'%('YES' if ok and ok6[0] else 'NO','YES' if ok and ok6[1] else 'NO'))
    print('\n\nREAD, NOT JUDGED (less the full count under two out, both sides; hbfw2 on the same seeds last)')
    c={n:X['C'] for n,X in (('M',M),('O',O),('B',B))}; t={n:X['T'] for n,X in (('M',M),('O',O),('B',B))}; YS={'M':SM,'O':S,'B':S}
    for n,X in (('M',M),('O',O),('B',B)):
        q=X['C'][X['C'].base==1].v.quantile([.2,.4,.6,.8]).values
        for d in (c[n],t[n]): d['fifth']=np.where(d.v.isna(),0,np.digitize(d.v,q)+1); d['inns']=np.select([d.inn<=3,d.inn<=6,d.inn<=9],['1-3','4-6','7-9'],'extra')
    def line(l,f,col='tr',src=c):
        r={n:rate(src[n].y[f(src[n])],src[n][col][f(src[n])],YS[n]) for n in 'MOB'}; a,b=r['M'],r['O']; e=(a[1]**2+b[1]**2)**.5; w=(b[0]-a[0])/e if e==e and e else np.nan
        print('  %-34s MLB %6.2f (%.2f) | ours %6.2f (%.2f) | %+5.2f %+5.1f %-3s | %s | hbfw2 %.2f'%(l,a[0],a[1],b[0],b[1],b[0]-a[0],w,'***' if abs(w)>3 else '**' if abs(w)>2 else '','%.2f to %.2f'%(min(b[2]),max(b[2])),r['B'][0])); return w
    print('second, outs by score (do they multiply?)'); w=[line('%d out, %s'%(i,SC[j]),lambda d,i=i,j=j:(d.base==1)&(d.outs==i)&(d.sc==j)) for i in range(3) for j in range(7)]; print('  of 21: past two errors %d, past three %d'%(sum(abs(v)>2 for v in w),sum(abs(v)>3 for v in w)))
    print('third by score'); [line(SC[j],lambda d,j=j:(d.base==2)&(d.sc==j)) for j in range(7)]; [line('7th on, '+SC[j],lambda d,j=j:(d.base==2)&(d.sc==j)&(d.late==1)) for j in range(7)]; line('third in all',lambda d:d.base==2)
    for b,n in ((1,'second'),(2,'third')): print(n+' by the runner\'s speed, own fifths (of chances of second)'); [line('fifth %d'%i,lambda d,i=i,b=b:(d.base==b)&(d.fifth==i)) for i in range(1,6)]
    print('speed by outs, second'); [line('%d out, fifth %d'%(o,i),lambda d,i=i,o=o:(d.base==1)&(d.outs==o)&(d.fifth==i)) for o in range(3) for i in range(1,6)]
    print('how fast our chances lean by outs: mean ft/s of chances of second, none, one, two out:',{n:[round(d.v[(d.base==1)&(d.outs==o)].mean(),2) for o in range(3)] for n,d in c.items()})
    print('second, the spread: 10th, 50th, 90th of 100 chances')
    for n in 'MOB':
        d=c[n][c[n].base==1]
        for l,k,m in (('runners of 60 chances','who',60),('clubs','club',0)): g=d.groupby(['y',k]).tr.agg(['size','mean']); g=100*g['mean'][g['size']>=m]; print('  %-6s %-22s %s [%d]'%({'M':'MLB','O':'ours','B':'hbfw2'}[n],l,' '.join('%5.1f'%v for v in np.percentile(g,[10,50,90])),len(g)))
    for b,n in ((1,'second'),(2,'third')):
        print('outs of 100 tries of '+n); line('all',lambda d:d.base==b,'out',t); [line('%d out'%i,lambda d,i=i:(d.base==b)&(d.outs==i),'out',t) for i in range(3)]; [line(SC[j],lambda d,j=j:(d.base==b)&(d.sc==j),'out',t) for j in range(7)]; [line('fifth %d'%i,lambda d,i=i:(d.base==b)&(d.fifth==i),'out',t) for i in range(1,6)]
        print('  by the runner\'s jump, thirds of his own side\'s tries, quick to slow (MLB\'s jump isn\'t in the codes):',{k:' '.join('%.1f'%(100*v) for v in (lambda x:x.out.groupby(pd.qcut(x['j%d'%b],3,labels=False)).mean())(t[k][t[k].base==b])) for k in 'OB'})
    print('first and third, second base'); line('tried of 100 chances',lambda d:(d.base==1)&(d.occ==5)); line('outs of 100 tries',lambda d:(d.base==1)&(d.occ==5),'out',t)
    for b,n in ((1,'second'),(2,'third')): print(n+' by innings'); [line(i,lambda d,i=i:(d.base==b)&(d.inns==i)) for i in ('1-3','4-6','7-9','extra')]
    print('steals and men caught a season, every try')
    for n,X in (('MLB',M),('ours',O),('hbfw2',B)):
        for b in (1,2): u=X['Tall'][X['Tall'].base==b]; g=u.groupby('y').out.agg(['size','sum']); print('  %-6s %-7s tries %.0f, steals %.0f, caught %.0f | tries by season %s'%(n,{1:'second',2:'third'}[b],g['size'].mean(),(g['size']-g['sum']).mean(),g['sum'].mean(),' '.join(map(str,g['size']))))
    print(runs)
