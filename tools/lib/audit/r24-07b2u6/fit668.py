# 7b2u6 part 3: fit the levers and tables on every chance of a played arm (emu668.py), aiming each fitted row at MLB's; where a played round of the same levers is given, the emulator's own miss on that round is taken back.
#   python3 -W ignore fit668.py DIR ARM LEVERS|who OUT(name) SEED ..   -> arms/lOUT.json (levers), arms/OUT.json (the arm), DIR/OUT-lev.json
import sys; from emu668 import *
D,arm,src,out=sys.argv[1:5]; S=[int(x) for x in sys.argv[5:]]; l0=WHO if src=='who' else json.load(open(H+'/arms/l%s.json'%src)); B=json.load(open('%s/%s.rows.json'%(D,arm)))
c,t=load(D,arm,S); C={b:c[c.base==b].reset_index(drop=True) for b in (1,2)}; n0={1:'second',2:'third'}
E0={b:emu(C[b],l0,b) for b in C}; W0={b:E0[b]['g0']*mult(l0['when'],C[b],b-1) for b in C}; TG={1:{},2:{}}
for b in C:         # a cell's target: the emulated tries as played x MLB's rate over the played one (score before the 7th worked out from all innings and the 7th on, as fit662.py)
    nf=(~((C[b].b==3)&(C[b].s==2)&(C[b].outs<2))).values; T=lambda k:B['cells'][n0[b]+'|'+k]
    for n,i,nm,f in cells(b):
        m,o=T(nm)
        if b==1 and n=='score' and i[0]==0: q=f(C[b]).sum()/((C[b].sc==i[1]).sum()); m7,o7=T('7th on, '+SC[i[1]]); m=(m-(1-q)*m7)/q; o=(o-(1-q)*o7)/q
        TG[b][nm]=W0[b][f(C[b]).values&nf].sum()*m/o
# the emulator's own miss on the played arm: outs, foot, slow less fast
mis={b:rows(C[b],E0[b],W0[b]) for b in C}; tp=t.copy(); new0='after' in l0; import read668 as R; tp=R.tries(D,arm,S,new0); off={}
for b in C: k=tp[tp.base==b]; O=B['out'][str(b)]; off[b]=dict(out=100*k.out.mean()-mis[b]['out'],pre=O[0]-O[1]); print(' %s as played: thrown on, caught %.1f, emulated %.1f; every kind of try, caught %.1f; emulated foot %.2f, slow less fast %.2f, gain sd %.2f; tries played %d, emulated %.0f'%(n0[b],100*k.out.mean(),mis[b]['out'],O[0],mis[b]['foot'],mis[b]['slow'],mis[b]['sdg'],len(k),W0[b].sum()))
AIM={1:dict(out=21.7-off[1]['out']-off[1]['pre'],foot=-3.5,sdg=3.77,slow=1.6,gain=10.9),2:dict(out=19.1-off[2]['out']-off[2]['pre'],foot=-2.2,gain=15.65)}; F=dict(foot={1:0,2:0},slow=0)
if new0: F=json.load(open(D+'/%s.own.json'%arm)) if os.path.exists(D+'/%s.own.json'%arm) else F
if new0:
    d=tp[tp.base==1].groupby(['y','r']).agg(n=('out','size'),TG=('gain','mean'),v=('v','mean')).reset_index(); s=R.slow(d); AIM[1]['slow']-=s[0]-s[2]-mis[1]['slow']
new=json.loads(json.dumps(l0)); new.pop('luck',None)
if not new0: new.update(run=[.85,1.05],sd=.19,seen=.3,after=[.25,.25],level=[-.1,-.1])
gM,vM=mlbwho()['gap'][0],mlbwho()['vgap'][0]; g0,v0=gapof(C[1],W0[1]); wantgap=g0/v0+gM/vM-B['W']['gap'][1]/B['W']['vgap'][1]
def ev(b): e=emu(C[b],new,b); w=e['g0']*mult(new['when'],C[b],b-1); return e,w,rows(C[b],e,w)
for it in range(4):
    def f(x): new['level'][0],new['after'][0],new['sd'],new['seen'],new['run'][0]=x; r=ev(1)[2]; a=AIM[1]; return [(r['out']-a['out'])/.6,(r['foot']-a['foot'])/.2,(r['sdg']-a['sdg'])/.05,(r['slow']-a['slow'])/.15,(r['gain']-a['gain'])/.05]
    q=least_squares(f,[new['level'][0],new['after'][0],new['sd'],new['seen'],new['run'][0]],bounds=([-.6,.03,.05,.001,.5],[.6,.6,.5,.98,1.3]),x_scale=[.1,.1,.1,.2,.1],diff_step=.02,ftol=1e-4,xtol=1e-3,max_nfev=8); f(q.x)
    def h(x): new['level'][1],new['after'][1],new['run'][1]=x; r=ev(2)[2]; return [(r['out']-AIM[2]['out'])/1.,(r['foot']-AIM[2]['foot'])/.3,(r['gain']-AIM[2]['gain'])/.05]
    q2=least_squares(h,[new['level'][1],new['after'][1],new['run'][1]],bounds=([-.6,.03,.5],[.6,.6,1.6]),x_scale=[.1,.1,.1],diff_step=.02,ftol=1e-4,xtol=1e-3,max_nfev=8); h(q2.x)
    for b in C: tables(new,C,emu(C[b],new,b),TG,b)
    e,w,r=ev(1); g,v=gapof(C[1],w); new['green']+=.8*(wantgap-g/v)
    print(' pass %d: run %.3f %.3f level %+.3f %+.3f after %.3f %.3f sd %.3f seen %.3f green %.3f | %s'%(it,*new['run'],*new['level'],*new['after'],new['sd'],new['seen'],new['green'],' '.join('%s %.2f'%z for z in r.items())),flush=True)
for b in C: tables(new,C,emu(C[b],new,b),TG,b)
for b in C: r=ev(b); print(' '+n0[b],'aims',{k:round(float(v),2) for k,v in AIM[b].items()},'| '+' '.join('%s %.2f'%z for z in r[2].items()),'| most a go chance is %.2f'%r[1].max())
rd=lambda x:[rd(y) for y in x] if isinstance(x,(list,tuple,np.ndarray)) else {k:rd(y) for k,y in x.items()} if isinstance(x,dict) else round(float(x),4); new=rd(new); print(new)
a=json.load(open(H+'/../r24-07b2u4/arms/who.json')); a['STEAL.luck']=None; a.update({'CPU.steal.when':new['when'],'CPU.steal.green':new['green'],'STEAL.clock':True,'STEAL.run':new['run'],'STEAL.try':dict(sd=new['sd'],seen=new['seen']),'STEAL.after':new['after'],'STEAL.level':new['level']})
json.dump(a,open(H+'/arms/%s.json'%out,'w')); json.dump(new,open(H+'/arms/l%s.json'%out,'w')); json.dump(new,open('%s/%s-lev.json'%(D,out),'w'))
