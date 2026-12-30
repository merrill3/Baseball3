# 7b2u14, before any season: feet to go at the catch by the pitcher's hand on ordinary tries, ours as played, and how far each lever moves it (emulator).   python3 -W ignore hand678.py c4 SEED ..
from lib678 import *; arm=sys.argv[1]; S=[int(x) for x in sys.argv[2:]]; l0=lev5(arm); c,t=load(DD,arm,S); t=E0.tries(DD,arm,S,l0,t); c=c[c.base==1].reset_index(drop=True); t=t[t.base==1]
lf=c.groupby(['y','p']).left.first(); left=[lf.get((y,p),np.nan) for y,p in zip(t.y,t.p)]; ok=~np.isnan(left)
r=lambda x:'right %.2f, left %.2f, left less right %+.2f; at release %+.2f'%(x['dR'],x['dL'],x['dhand'],x['relhand'])
pid=lambda k:pd.factorize(k.p.astype(str)+'/'+k.y.astype(str))[0]; g=t[ok]; hh=np.array(left)[ok]
P=hrows(g.T2,g.d,hh,pid(g),np.ones(len(g))); y=[hrows(q.T2,q.d,np.array(left)[ok][(g.y==s).values],pid(q),np.ones(len(q)))['dhand'] for s in S for q in [g[g.y==s]]]
print('MLB: right 56.48, left 55.89, left less right -.59 (.08); at release +.27'); print('%s as played (%d tries): %s | by season %s, error %.2f'%(arm,len(g),r(P),' '.join('%+.2f'%v for v in y),np.std(y,ddof=1)/len(y)**.5))
C=['p','v','rk','occ','left']; pk=pid(c)
def em(l,hd=None):
    c.attrs.clear(); H,A=prep(c) if hd else (None,None); 
    if hd: l=dict(l,handed=rates(.602)); e,w,_=both(c,H,A,l); return hrows(e['T2'],e['d'],A.left,pid(A),w)
    c.attrs.pop('K10',None); e=E0.emu(c,l,1); return hrows(e['T2'],e['d'],c.left,pk,e['g0']*mult(l['when'],c,0))
b=em(l0); print('emulated: '+r(b)); print('with the starts handed: '+r(em(l0,1)))
fl=c.groupby('left').agg(n=('fl','size'),fl=('fl','mean'),v=('v','mean')); print('the pitch in the air, s: right %.4f, left %.4f'%tuple(fl.fl))
cp=lambda:json.loads(json.dumps(l0))
def vary(nm,f): l=cp(); f(l); x=em(l); print('  %-34s left less right %+.3f (moved %+.3f) | tries left over right moved x%.2f'%(nm,x['dhand'],x['dhand']-b['dhand'],1 if 'hand' not in nm else l['when']['hand'][0][1]/l['when']['hand'][0][0]/(l0['when']['hand'][0][1]/l0['when']['hand'][0][0])))
def st(k,v,i=None):
    def f(l):
        if i is None: l[k]=v
        else: l[k][i]=v
    return f
vary('hand: left x.5',lambda l:l['when']['hand'][0].__setitem__(1,l['when']['hand'][0][1]*.5)); vary('hand: left x2',lambda l:l['when']['hand'][0].__setitem__(1,l['when']['hand'][0][1]*2))
for k,vs,i in (('sd',(.06,.11,.25),None),('seen',(.05,.95),None),('level',(l0['level'][0]-.1,l0['level'][0]+.1),0),('after',(.12,.3),0),('run',(.7,.9),0),('hold',(0.,.12),None),('adapt',(.1,.8),None),('at',(0.,1.2),None),('green',(.1,.5),None),('habit',(.2,1.),None)):
    for v in vs: vary('%s %.3g'%(k,v),st(k,v,i))
