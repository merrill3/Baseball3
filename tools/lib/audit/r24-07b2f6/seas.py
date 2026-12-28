# 7b2f6g (588): our OWN seasons' low balls (g4, seeds 545-547) through the field again with the point: the ruler that doesn't share the bench's aim (each ball's line is known, not written).   python3 -W ignore seas.py MAKE | READ ARM-STARTS ..
import sys; A_=sys.argv[1:]; sys.argv=['x','v0','YEARS=2024,2025']; from lib66 import *; import json
s=season43('g4',(545,546,547)); s=s[s.b>=0].reset_index(drop=True); E_=[0,70,80,85,90,94,98,102,130]
cell=lambda R,ev,D:np.asarray(R,int)*1000+np.clip(np.digitize(ev,E_),1,8)*50+np.clip(((np.asarray(D)+45)//5).astype(int),0,17)
if A_[0]=='MAKE':
    R=s.R.values.astype(int); far=np.hypot(s.x,s.yy).clip(30,300); aa=s.aa if 'aa' in s else 0; np.c_[s.ev,s.la,s.q,aa,1-R,s.b,far].astype('f4').tofile('/root/w/qs.f32')
    key=s.seed.astype(int)*10**6+s.batter.astype('category').cat.codes*2+s.R; g=s.groupby(key).q.agg(['sum','size']); mu=s.groupby('R').q.mean(); n=key.map(g['size'])-1; tp=((key.map(g['sum'])-s.q-n*s.R.map(mu))/(n+119)).values   # already toward right field: the rule's slope times it
    sys.argv=['x','YEARS=2024,2025']; src=open('place.py').read(); ns={}; exec(src[src.index('import json'):src.index("q=pd.read_pickle")],dict(pd=pd,np=np,os=os),ns); SP=ns['SP']; L=[l for l in src.split('\n') if l.startswith('B_=')][0]; exec(L,ns); B_,SDa,SDd=ns['B_'],ns['SDa'],ns['SDd']; o=np.zeros((len(s),16),'f4'); st=np.where(s.b>=2,2,np.where(s.b==1,1,0)); T3=('empty','first','other')
    for z,rule in (('sT',False),('sF',True)):
        for m_,p in enumerate(('1B','2B','3B','SS')):
            for r in (1,0):
                for t in range(3):
                    k=(R==r)&(st==t); d,a=SP[T3[t]]['R' if r else 'L'][p]; e=B_[p,r]*tp[k] if rule and p!='1B' else np.zeros(k.sum()); o[k,4*m_]=a+e; o[k,4*m_+1]=d; o[k,4*m_+2]=SDd[p,r] if rule and p!='1B' else 7.5; o[k,4*m_+3]=np.radians(max(SDa[p,r]**2-e.var(),.5)**.5)*d if rule and p!='1B' else 7.5
        o.tofile('/root/w/st%s.f32'%z)
    print('balls',len(s),'| bat side R %.2f, aa known %s'%(R.mean(),'aa' in s)); sys.exit()
M=real(YR); q=pd.read_pickle('/root/w/q.pkl').drop_duplicates('ab').set_index('ab').q; mc=pd.Series(cell(M.R,M.ev,M.ab.map(q))).value_counts(normalize=True); sc=pd.Series(cell(s.R,s.ev,s.q)).value_counts(normalize=True); nd=lambda w:w.groupby(w.index//50).transform('sum'); mix=((mc/nd(mc))*pd.Series(mc.index//50,mc.index).map(sc.groupby(sc.index//50).sum())).fillna(0)
hi=lambda d:s4([1000*((d.hit>0)&~d.thru&(d.ev>=a)&(d.ev<b)).sum()/len(d) for a,b in ((0,70),(70,85),(85,130))],'%.0f')
def row(n,d,c):
    c=np.zeros(len(d),int) if c is None else c; r=pd.Series(d.thru.values*1.).groupby(c).mean(); f=lambda w:1000*np.nansum(w*r.reindex(w.index))/np.nansum(w*r.reindex(w.index).notna()); g=d.q0 if 'q0' in d else d.q; Z=((-46,-34),(-34,-21),(-21,-8),(-8,0),(0,12),(12,25),(25,46)); t=s4([1000*(d.thru&(g>=a)&(g<b)).sum()/len(d) for a,b in Z],'%.0f')
    print('%-9s through %4.0f (R %.0f L %.0f), by direction %s%s | outs %.1f | infield hits %.0f, to 70 to 85 up %s | who has it 1B 2B 3B SS P %s'%(n,1000*d.thru.mean(),*[1000*d[d.R==x].thru.mean() for x in (True,False)],t,'' if n=='MLB' else ', on MLB\'s directions %.0f'%f(mix),100*d.out.mean(),1000*((d.hit>0)&~d.thru).mean(),hi(d),s4([100*(d.pos==p).mean() for p in (3,4,5,6,1)],'%.1f')))
M['q0']=M.ab.map(q); print('by direction: -46 -34 -21 -8 0 12 25 46'); row('MLB',M,None); s['pos']=s.pos.astype(int); s['q0']=s.q; row('seasons',s,cell(s.R,s.ev,s.q))
for a in A_[1:]:
    o=pd.DataFrame(np.fromfile('/root/w/t/%s.f32'%a,'f4').reshape(-1,28).astype('f8'),columns=OC); i=o.i.astype(int).values
    for c in ('ev','la','R'): o[c]=s[c].values[i]
    o['R']=o.R.astype(bool); o['q0']=s.q.values[i]; o=o[o.foul==0].copy(); o['pos']=o.who+1; o['hit']=(o.tb>0)*1; o['err']=(o.code==7)*1; o['out']=(o.hit==0)&(o.err==0); o['thru']=o.pos>=7; row(a,o,cell(o.R,o.ev,o.q0))
