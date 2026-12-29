# 7b2u: the reads owed on hbfw2, and what our steal code does in play.   python3 -I -W ignore owed.py > out/owed.txt
#   Going rates: singles with second empty (first to third) and with a man on second (home), bunts and errors out; a try is reaching that base or being put out going for it (7b2z's chances.py, its MLB rows in /root/w/ch.pkl); runner-seasons of 30 chances or more, and every season of ours apart.
import json,pickle,numpy as np,pandas as pd
from concurrent.futures import ProcessPoolExecutor as Pool
def one(s):
    r=[]
    for l in open('/root/w/r658/hbfw2-%d.ev'%s):
        if not l.startswith('{"k":"x"'): continue
        x=json.loads(l)
        if x.get('code')!='1B' or x.get('foul') or x.get('bb')=='bunt' or x.get('err'): continue
        outs=[(e[2],e[3]) for e in x['ex'] if e[0]=='out']
        for b,need in ((0,3),(1,4)):
            i=x['on'][b]
            if not i or (b==0 and x['on'][1]): continue
            e=x['rn'][b]; at=[q[0] for q in outs if q[1]==i]; r.append((s,b,i,e,at[0] if at else -1,int(e>=need),x['o']))
    return r
def load():
    with Pool(4) as p: z=sum(p.map(one,(651,652,653,654)),[])
    return pd.DataFrame(z,columns='y b who end at up outs'.split())
if __name__=='__main__':
    L=[json.load(open('/root/w/r658/hbfw2-%d.look'%s)) for s in (651,652,653,654)]
    print("BALL.second's rule: a fielder asked about the man on second, a season",[x['asked'] for x in L],'of them already stealing third',[x['going'] for x in L],'mean %.1f'%np.mean([x['going'] for x in L]))
    d=load(); q=d[d.end==0]; print('put out on singles, base recorded',q.groupby(['b','at']).size().to_dict())
    d['out']=((d.end==0)&(d['at'].isin([0,4,-1])*(d.b==1)|((d['at']==3)|(d['at']>3)|(d['at']==0))*(d.b==0)))*1; d['go']=((d.up==1)|(d.out==1))*1
    m=pd.read_pickle('/root/w/ch.pkl'); rng=np.random.default_rng(1)
    def show(n,k,v):
        k=k.groupby(['who','y']).go.agg(['size','mean']); p=(k['size']*k['mean']).sum()/k['size'].sum(); z=k[k['size']>=v]; c=np.mean([np.percentile(100*rng.binomial(z['size'],p)/z['size'],[10,50,90]) for _ in range(200)],0)
        print('  %-26s chances %6d, all %.1f of 100 | %3d runner-seasons of %d or more: %s | chance alone %s'%(n,k['size'].sum(),100*p,len(z),v,' '.join('%5.1f'%x for x in np.percentile(100*z['mean'],[10,50,90])),' '.join('%5.1f'%x for x in c)))
    for b,k,n in ((0,'1to3','first to third'),(1,'2toH','second to home')):
        a=m[m.kind==k]
        for v in (30,20):
            show('ours '+n,d[d.b==b],v); show('MLB  '+n,a,v)
    # what a try looks like in our code
    O=pickle.load(open('/root/w/O.pkl','rb')); p=O['P']; p=p[p.true>=0]; lead=np.where(((p.occ&2)>0)&((p.occ&4)==0),2,1); print('\nTHE CODE IN PLAY: the lead man who could go, each pitch')
    for b in (1,2):
        x=p[lead==b]; v=x['v%d'%b]; g=x[x.go>0]; t=g[g.fate=='steal']; bit=1<<(b-1); o=((t.cs&bit)>0).mean(); lo=[.68,.78][b-1]
        print('  base %d: true chance over pitches 10th 50th 90th %s; seen under %.2f on %.0f of 100 pitches; when he goes he sees %.3f, the truth is %.3f, he is safe on %.3f'%(b,' '.join('%.2f'%q for q in np.percentile(x.true,[10,50,90])),lo,100*(x.saw<lo).mean(),g.saw.mean(),g.true.mean(),1-o))
        print('     by speed (<26.5, to 27.5, to 28.5, up): true',' '.join('%.2f'%x.true[(v>=a)&(v<c)].mean() for a,c in ((0,26.5),(26.5,27.5),(27.5,28.5),(28.5,40))),'| by jump thirds, true',' '.join('%.2f'%z for z in x.groupby(pd.qcut(x['j%d'%b],3,labels=False)).true.mean()),'| goes of 1,000 by jump thirds',' '.join('%.0f'%(1000*z) for z in (x.go>0).groupby(pd.qcut(x['j%d'%b],3,labels=False)).mean()))
        for h in (0,1): print('     true chance over 1,000 goes under .70: ',end='') if h==0 else print('%.0f; under break-even .73 in truth %.0f'%(1000*(g.true<.70).mean(),1000*(g.true<.73).mean()))
    # the wild pitch takes a going man's steal; MLB's keeps it
    q=O['P']; print('  goes a season that a wild pitch or passed ball swallowed: %.0f'%((q.fate=='wild').sum()/4))
    # throws over, each man against himself (MLB)
    M=pickle.load(open('/root/w/M.pkl','rb')); p=M['P']; p=p[(p.occ==1)&~((p.b==3)&(p.s==2))]; p=p.assign(t=(p.fate=='steal')*1,k=p.over.clip(upper=2),w=p.r1+p.y.astype(str)); z=p[p.k==0].groupby('w').t.agg(['sum','size']); r=(z['sum']+.0155*50)/(z['size']+50); p['e']=p.w.map(r)
    print('\nTHROWS OVER, MLB, each man against his own rate with none (full count out): tries of 1,000 seen, his own rate gives'); 
    for k in (0,1,2): x=p[p.k==k]; print('  %d: %.1f, %.1f [%d]'%(k,1000*x.t.mean(),1000*x.e.mean(),len(x)))
    print('  throws over a chance with first alone, by speed fifth',end=' '); c=p.groupby('pa').agg(o=('over','max'),v=('v1','first')); print(' '.join('%.2f'%x for x in c.o.groupby(np.digitize(c.v,M['C'][M['C'].base==1].v.quantile([.2,.4,.6,.8]))).mean()))
    # two at once, by who could have gone alone (MLB, first and second)
    t=M['T']; t=t[(t.base==2)&(t.occ==3)&t.code.isin(['SB','CS','POCS'])]; print('  first and second, tries of third: %.0f a season, both went on %.0f of 100; third alone out %.1f, with both out %.1f; full count under two %.0f'%(len(t)/3,100*t.two.mean(),100*t.out[t.two==0].mean(),100*t.out[t.two==1].mean(),((t.b==3)&(t.s==2)&(t.outs<2)).sum()/3))
