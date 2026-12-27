# Part 1.10: our own FAIR flies (20 to 40; with fouls MLB's hold the glanced ones, ours not), each keeping the share of its best speed MLB's do in the same cell (quantile for quantile); then who is hard (98 up), and where the hard ones go: as they were fielded, and by the rule. Which cell makes the difference?   python3 swap.py
from lib7e import *
m=have(big()); m6=have(big((2026,))); o=have(our(*G4)); o=o[(o.meant>-900)]; m=pd.concat([m,m6]) if 'all' in sys.argv else m
for d in (m,o): d['top']=1.2242*d.bat_speed+.2018*d.release_speed; d['kept']=d.ev/d.top; d['u']=d.la-d.aa
A,B=[d[d.fair&d.la.between(20,40)&(d.bat_speed>55)].copy() for d in (m,o)]
EG=dict(ins=[-9,-.6,-.3,0,.3,.6,9],z=[-9,1.9,2.4,2.9,9],u=[-99,5,12,18,24,30,99],ad=[-99,-14,-6,1,8,15,99],bat=[0,67,71,75,199],aa=[-99,4,10,16,99]); COL=dict(ins='ins',z='z',u='u',ad='ad',bat='bat_speed',aa='aa')
def cell(d,ks): c=np.zeros(len(d),int); 
def cid(d,ks):
    c=np.zeros(len(d),int)
    for k in ks: c=c*10+np.digitize(d[COL[k]].values,EG[k][1:-1])
    return c
def put(ks):
    a,b=cid(A,ks),cid(B,ks); new=B.kept.values.copy(); lost=0
    for c in np.unique(b):
        i=np.flatnonzero(b==c); y=np.sort(A.kept.values[a==c])
        if len(y)<40: lost+=len(i); continue
        x=B.kept.values[i]; r=(np.argsort(np.argsort(x))+.5)/len(x); new[i]=np.interp(r,(np.arange(len(y))+.5)/len(y),y)
    return new,100*lost/len(B)
def say(n,kept,w=None):
    z=B.copy(); z['ev']=kept*z.top; h=z[z.ev>=98]; f=h[h.fair]; P=six(h); print('%-34s hard: %4.1f of 100 flies | fielded past 30: %4.1f | six parts'%(n,100*len(h)/len(z),100*(f.p<-30).mean()),T(100*np.histogram(f.p,D6)[0]/(f.p.abs()<45).sum()),'| by the rule',T(P),'| ad %.1f sd %.1f, u %.1f'%(h.ad.mean(),h.ad.std(),h.u.mean()),flush=True); return h
h=A[A.ev>=98]; print('MLB'.ljust(34),'hard: %4.1f of 100 flies |               %4.1f | six parts'%(100*len(h)/len(A),100*(h.p[h.fair]<-30).mean()),T(100*np.histogram(h.p[h.fair],D6)[0]/h.fair.sum()),'| by the rule',T(six(h)),'| ad %.1f sd %.1f, u %.1f'%(h.ad.mean(),h.ad.std(),h.u.mean()))
say('ours',B.kept.values)
for ks in ([],['ins'],['z'],['u'],['ad'],['ins','z'],['ins','u'],['ad','u'],['ins','z','u'],['ins','ad','u'],['ins','z','ad'],['ins','z','ad','u']): k,l=put(ks); say("kept as MLB's by "+('+'.join(ks) or 'nothing (one curve)')+(' (%.0f%% left)'%l if l>1 else ''),k)
# and MLB's mix of flies (direction and angle), our own meeting and all
def mix(ks,kept,n):
    a,b=cid(A,ks),cid(B,ks); na,nb=np.bincount(a,minlength=99999)/len(a),np.bincount(b,minlength=99999)/len(b); w=(na/np.maximum(nb,1e-9))[b]; z=B.copy(); z['ev']=kept*z.top; k=(z.ev>=98).values; f=k&z.fair.values; p=z.p.values; print('%-52s fielded past 30: %4.1f | six parts'%(n,100*np.average(p[f]<-30,weights=w[f])),T(100*np.histogram(p[f],D6,weights=w[f])[0]/w[f].sum()))
mix(['ad'],B.kept.values,"MLB's mix of directions"); mix(['u'],B.kept.values,"MLB's mix of angles"); mix(['ad','u'],B.kept.values,"MLB's mix of both"); mix(['ad','u'],put(['ins','z','ad','u'])[0],"MLB's mix of both and its meeting")
