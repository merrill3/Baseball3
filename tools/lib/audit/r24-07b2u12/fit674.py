# 7b2u12: 7b2u8's fit670.py with the aims changed (plan.md, part 2): the jump's spread on feet to go at the catch (sd, and the 10th and 90th from the mean) in place of the gain's spread; caught 21.4, the tenth 10.2, Hold's spread by one code for both sides (out/mlb674.json, rel674.py). Run by round674.sh inside a scratch copy of 7b2u8's folder.
#   python3 -u -W ignore fit674.py DIR ARM OUT MLB674.json SEED ..   -> arms/lOUT.json, arms/OUT.json, DIR/OUT-lev.json      ONLY=1: print the misses and stop
import sys; from emu670 import *; import read668 as R; from lib661 import noise
D,arm,out=sys.argv[1:4]; M4=json.load(open(sys.argv[4])); S=[int(x) for x in sys.argv[5:]]; l0=lev(arm); B=json.load(open('%s/%s.rows.json'%(D,arm)))
c,t=load(D,arm,S); t=tries(D,arm,S,l0,t); C={b:c[c.base==b].reset_index(drop=True) for b in (1,2)}; n0={1:'second',2:'third'}; new=json.loads(json.dumps(l0))
if arm=='c1': new['hold']=.0764
if arm=='b2': new['lead']=[12.,15.5]; new['hold']=.06; new['adapt']=.6
E0={b:emu(C[b],l0,b) for b in C}; W0={b:E0[b]['g0']*mult(l0['when'],C[b],b-1) for b in C}; TG={1:{},2:{}}
for b in C:         # a cell's target, as fit668.py: the emulated tries x MLB's rate over the played one
    nf=(~((C[b].b==3)&(C[b].s==2)&(C[b].outs<2))).values; T=lambda k:B['cells'][n0[b]+'|'+k]
    for n,i,nm,f in cells(b):
        m,o=T(nm)
        if b==1 and n=='score' and i[0]==0: q=f(C[b]).sum()/((C[b].sc==i[1]).sum()); m7,o7=T('7th on, '+SC[i[1]]); m=(m-(1-q)*m7)/q; o=(o-(1-q)*o7)/q
        TG[b][nm]=W0[b][f(C[b]).values&nf].sum()*m/o
def wsd(x,w): m=(w*x).sum()/w.sum(); i=np.argsort(x); u=(np.cumsum(w[i])-.5*w[i])/w.sum(); a,b=np.interp([.1,.9],u,x[i]); return dict(sdd=((w*(x-m)**2).sum()/w.sum())**.5,d10=a-m,d90=b-m)
_er=erows
def erows(c,e,w,b):
    r=_er(c,e,w,b)
    if b==1: r.update(wsd(e['d'],w))
    return r
MLB={1:dict(out=21.4,tenth=10.2,gain=10.9,sdd=M4['sdd'],d10=M4['d10'],d90=M4['d90'],slow=1.6,dpop=.52,hold=M4['hold_noise'],sf=5.4),2:dict(out=19.1,tenth=5.0,gain=15.65)}; AIM={}; SAY={}
for b in C:         # played: outs of every kind of try (the coin in: nothing smoother has pickoffs and the rest), the catcher's tenth with the last coin taken out, the others as played
    k=t[t.base==b]; m=erows(C[b],E0[b],W0[b],b); O=B['out'][str(b)]; coin=100*k.pout.mean(); p=dict(out=O[0]-O[1]+coin,gain=k.gain.mean()); p.update(wsd(k.d.values,np.ones(len(k))) if b==1 else {}); q=played(t,b,'pout'); p.update(tenth=q['tenth'][0],dpop=q['dpop'][0]); s=R.slow(k.groupby(['y','r']).agg(n=('out','size'),TG=('gain','mean'),v=('v','mean')).reset_index()); p['slow']=s[0]-s[2]
    if b==1: g=k.gain.values; one=np.ones(len(k)); z=k.groupby(['y','p']).gain.agg(['size','mean']); p['hold']=noise(z['mean'],z['size'])[0]; th=thirds(k.v.values,one); p['sf']=100*(k.pout.values[th==0].mean()-k.pout.values[th==2].mean())
    AIM[b]={x:MLB[b][x]-p[x]+m[x] for x in MLB[b]}; print(' %s on %s: '%(n0[b],arm)+' | '.join('%s played %.2f, emulated %.2f, MLB %.2f'%(x,p[x],m[x],MLB[b][x]) for x in MLB[b])+' | outs with the coin %.1f, without it %.1f; tries %d'%(O[1],coin,len(k)),flush=True)
if os.environ.get('ONLY'): sys.exit()
new['path']=87.75
gM,vM=mlbwho()['gap'][0],mlbwho()['vgap'][0]; g0,v0=gapof(C[1],W0[1]); wantgap=g0/v0+gM/vM-B['W']['gap'][1]/B['W']['vgap'][1]
def ev(b): e=emu(C[b],new,b); w=e['g0']*mult(new['when'],C[b],b-1); return e,w,erows(C[b],e,w,b)
SCL=dict(out=.3,tenth=.3,gain=.05,sdd=.05,d10=.1,d90=.1,slow=.1,dpop=.04,hold=.02,sf=.3)
for it in range(3 if arm=='b2' else 2):
    def f(x): new['level'][0],new['after'][0],new['sd'],new['seen'],new['run'][0],new['at'],new['adapt'],new['hold']=map(float,x); r=ev(1)[2]; return [(r[q]-AIM[1][q])/SCL[q] for q in AIM[1]]
    q=least_squares(f,[new['level'][0],new['after'][0],new['sd'],new['seen'],new['run'][0],new['at'],new['adapt'],new['hold']],bounds=([-.6,.03,.05,.001,.5,0,0,0],[.6,.6,.5,.999,1.3,1.5,1.2,.3]),x_scale=[.1,.1,.1,.3,.1,.3,.2,.03],diff_step=.02,ftol=1e-4,xtol=1e-3,max_nfev=8); f(q.x)
    def h(x): new['level'][1],new['after'][1],new['run'][1]=map(float,x); r=ev(2)[2]; return [(r[q]-AIM[2][q])/SCL[q] for q in AIM[2]]
    q2=least_squares(h,[new['level'][1],new['after'][1],new['run'][1]],bounds=([-.6,.03,.5],[.9,1.2,1.6]),x_scale=[.1,.1,.1],diff_step=.02,ftol=1e-4,xtol=1e-3,max_nfev=8); h(q2.x)
    for b in C: tables(new,C,emu(C[b],new,b),TG,b)
    e,w,r=ev(1); g,v=gapof(C[1],w); new['green']+=.8*(wantgap-g/v)
    print(' pass %d: run %.3f %.3f level %+.3f %+.3f after %.3f %.3f sd %.3f seen %.3f at %.3f adapt %.3f hold %.4f green %.3f | %s'%(it,*new['run'],*new['level'],*new['after'],new['sd'],new['seen'],new['at'],new['adapt'],new['hold'],new['green'],' '.join('%s %.2f'%z for z in r.items())),flush=True)
for b in C: tables(new,C,emu(C[b],new,b),TG,b)
for b in C: r=ev(b); print(' '+n0[b],'aims',{k:round(float(v),2) for k,v in AIM[b].items()},'| '+' '.join('%s %.2f'%z for z in r[2].items()),'| most a go chance is %.2f'%r[1].max())
rd=lambda x:[rd(y) for y in x] if isinstance(x,(list,tuple,np.ndarray)) else {k:rd(y) for k,y in x.items()} if isinstance(x,dict) else round(float(x),4); new=rd(new); print(new)
a=json.load(open(H+'/../r24-07b2u4/arms/who.json')); a['STEAL.luck']=None; a.update({'CPU.steal.when':new['when'],'CPU.steal.green':new['green'],'STEAL.clock':True,'STEAL.run':new['run'],'STEAL.try':dict(sd=new['sd'],seen=new['seen']),'STEAL.after':new['after'],'STEAL.level':new['level'],'STEAL.path':new['path'],'STEAL.adaptAt':new['at'],'STEAL.adapt':new['adapt'],'STEAL.hold':dict(sd=new['hold']),'STEAL.lead':new['lead']})
json.dump(a,open(H+'/arms/%s.json'%out,'w')); json.dump(new,open(H+'/arms/l%s.json'%out,'w')); json.dump(new,open('%s/%s-lev.json'%(D,out),'w'))
