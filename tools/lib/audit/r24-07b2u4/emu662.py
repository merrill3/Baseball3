# 7b2u4: what a luck (or a CPU.steal.min) would give, worked out on seasons already played, no new play: the recorder keeps the chance the lead man saw and the true one on every pitch, so his margin is known and any luck, feet, green, min can be put through the rule for going.
#   python3 -W ignore emu662.py DIR ROUND SEED ..        (second base; tries drawn pitch by pitch; the level of tries set to MLB's 8.14 of 100 chances)
import sys; from lib662 import *; from fit662 import lev,Sd,zmap
RATE,MIN,FULL=.067,.68,.85
def load(D,r,S):
    out=[]
    for s in S:
        P,_,_=L._one('%s/r%d-%d.st'%(D,r,s),s); d=P[(P.occ&1>0)&(P.occ&2==0)&(P.saw>=0)][['y','gid','occ','r1','v1','j1','outs','left','lead','inn','saw','true','go','b','s','sb','cs']].copy(); out.append(d)
    return pd.concat(out,ignore_index=True)
if __name__=='__main__':
    D=sys.argv[1]; r=int(sys.argv[2]); S=[int(x) for x in sys.argv[3:]]; l=lev(r); d=load(D,r,S); Z=zmap(D,[r],S); Z.update({}); sd=Sd(l['luck']); lg=lambda p:np.log(p/(1-p)); q=lambda x:lg(np.clip(x,.0005,.9995))*sd
    d['m']=q(d.true); d['e']=q(d.saw)-d.m; d['z']=[Z.get(k,0.) for k in zip(d.y,d.r1)]; w=l['when']; st=L.state(d.copy()); d['tab']=np.array(w['outs'][0])[st.outs]*np.array(w['score'])[st.late,st.sc]*np.array(w['hand'][0])[st.left]
    u=np.log(d.j1/.12)/np.log(.8); rng=np.random.default_rng(1); P=L._one
    opp=pd.concat([L._one('%s/r%d-%d.st'%(D,r,s),s)[0][['y','occ','r1','v1','j1']] for s in S]); opp=opp[opp.occ==1].groupby(['r1','y']).agg(n_init=('occ','size'),v=('v1','mean'),j=('j1','mean')).reset_index().rename(columns={'r1':'id'}); nchance=None
    # feet: 1 ft of lead is 1/speed s; a lead step also moves the jump by his own j; the battery makes up adapt (.8) of time against the average runner's legs, so what is left of a runner's own start is .2 of tFlat's and .8 of the same start at 27.5 ft/s: nearly the whole
    base=None; print('of 100 tries: played in round %d %.1f'%(r,100*d.cs[(d.go>0)&((d.sb|d.cs)>0)].gt(0).mean()))
    print(' luck  min  feet | tries at the same tables, x now | outs of 100 | thirds of speed | thirds of gain | spread, a foot | tries thirds (level set) habit share')
    for luck,mn,feet in [(l['luck'],MIN,l['feet'])]+[(a,b,.44) for a in (.04,.08,.12,.16,.2,.25,.3) for b in (.68,)]+[(a,b,.44) for a in (.16,.25,.3) for b in (.75,.8)]:
        df=feet-l['feet']; shift=df*(u/27.5-(d.j1-.12)); s2=Sd(luck); m=d.m+shift; seen=1/(1+np.exp(-(m+d.e)/s2)); tr=1/(1+np.exp(-m/s2)); full=max(FULL,mn+.1)
        go=np.where(seen<mn,0,RATE*np.minimum(1,(seen-mn)/(full-mn)))*d.tab*np.exp(l['green']*(d.v1-27.5)+l['habit']*d.z); 
        if base is None: base=go.sum(); want=base
        k=2894*4/142931*139120*1.0/go[d.occ==1].sum()/1.0; G=np.clip(go*k,0,.9); t=rng.random(len(d))<G; o=t&(rng.random(len(d))<1-tr); x=d.assign(t=t*1,o=o*1); x=x[x.occ==1].groupby(['r1','y']).agg(t=('t','sum'),n_cs=('o','sum')).reset_index().rename(columns={'r1':'id'})
        g=opp.merge(x,on=['id','y'],how='left').fillna(dict(t=0,n_cs=0)); uu=np.log(g.j/.12)/np.log(.8); g['H1']=12+uu; g['T1']=12+feet*uu; g['TG']=3+run(1.05-(.12+feet*(g.j-.12)),g.v); c=caught(g); w2=who(g,False)
        print(' %.3f %.2f %.2f | x%.2f | %.1f | %.1f %.1f %.1f | %.1f %.1f %.1f | %.1f %+.2f | %.2f %.2f %.2f %.2f %.0f'%(luck,mn,feet,go.sum()/base,c['all out'],*[c['out third %d'%i] for i in (1,2,3)],*[c['gain third %d'%i] for i in (1,2,3)],c['spread'],c['foot'],*[w2['tries third %d'%i] for i in (1,2,3)],w2['habit'],w2['share']))
