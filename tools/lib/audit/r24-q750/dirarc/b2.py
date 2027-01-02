import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from my import *
o=ours(); o=o[~o.high].reset_index(drop=True); ED=np.arange(12,49,3); o['k']=np.digitize(o.dep,ED)-1; o=o[o.bs>=50].reset_index(drop=True)
t=o.type.round().astype(int); i=np.where(t<=2,0,1); o['slow']=i==1
soft=lambda x:10*np.log1p(np.exp(x/10)); late=np.array([.0998,.0998])[i]*soft(o.tm-np.array([-5.0054,-21.224])[i]); early=np.array([.0091,.0784])[i]*soft(np.array([-20,0])[i]-o.tm+np.array([-5.0054,-21.224])[i]); o['late']=late; o['early']=early
print('bs = hz + dv: max gap %.3f | corr of (dvT-dv) with (late+early): %.4f ; slope %.3f | tm: mean %.1f SD %.1f'%(np.abs(o.bs-o.hz-o.dv).max(),np.corrcoef(o.dvT-o.dv,late+early)[0,1],np.polyfit(late+early,o.dvT-o.dv,1)[0],o.tm.mean(),o.tm.std()))
u=pd.factorize(o.unit)[0]; n=np.bincount(u); o['own']=o.bs-(np.bincount(u,o.bs)/n)[u]
def tab(q,nm):
    print('\n%s: by 3-inch step from 12 | n | bat speed | hitter\'s usual (hz) | dv | dv without the timing terms (dvT) | timing terms total (dv-dvT) | late term | early term | ms | slow-pitch share | mph | inside ft'%nm)
    for j in range(12):
        g=q[q.k==j]; e=g.groupby('y').bs.mean().std(ddof=1)/2
        print(' %2d-%2d n %6d | %.2f(%.2f) | %.2f | %+.2f | %+.2f | %+.2f | -%.2f | -%.2f | %+5.1f | %4.1f | %.1f | %+.2f'%(ED[j],ED[j]+3,len(g),g.bs.mean(),e,g.hz.mean(),g.dv.mean(),g.dvT.mean(),(g.dv-g.dvT).mean(),g.late.mean(),g.early.mean(),g.tm.mean(),100*g.slow.mean(),g.mph.mean(),g.ins.mean()))
tab(o,'ALL'); tab(o[~o.slow],'FASTBALLS (FF SI FC)'); tab(o[o.slow],'SLOW PITCHES')
for nm,q in (('fast 93 up',o[~o.slow&(o.mph>=93)]),('slow under 86',o[o.slow&(o.mph<86)])): print(nm,'bs',T([q.bs[q.k==j].mean() for j in range(12)]),'| dvT',T([q.dvT[q.k==j].mean() for j in range(12)],'%+.2f'),'| timing',T([(q.dv-q.dvT)[q.k==j].mean() for j in range(12)],'%+.2f'))
# each type's far-out fall: bs at 33-36 less bs at 45-48, and its pieces
print('\n change from step 33-36 to 45-48 (negative = falls): bat speed = hitter + dvT + timing; and the late/early terms')
for nm,q in [('all',o),('fast',o[~o.slow]),('slow',o[o.slow])]+[(('outside','middle','inside')[s],o[np.digitize(o.ins,[-.304,.168])==s]) for s in range(3)]:
    a,b=q[q.k==7],q[q.k==11]; d=lambda c:b[c].mean()-a[c].mean(); print('  %-8s bs %+.2f = hz %+.2f + dvT %+.2f + timing %+.2f (late %+.2f, early %+.2f) | slow share %.0f -> %.0f'%(nm,d('bs'),d('hz'),d('dvT'),(b.dv-b.dvT).mean()-(a.dv-a.dvT).mean(),-d('late'),-d('early'),100*a.slow.mean(),100*b.slow.mean()))
# re-weight: what would the all-pitch curve be if the slow share at each step stayed as at 33-36?
w0=o.slow[o.k==7].mean(); print(' fixed mix (slow share as at 33-36, %.0f of 100):'%(100*w0),T([w0*o.bs[(o.k==j)&o.slow].mean()+(1-w0)*o.bs[(o.k==j)&~o.slow].mean() for j in range(12)]))
# dvT pieces: within-batter, is dvT falling because of inside/reach (zone edge) or two strikes (not recorded) or selection of z?
print(' dvT by step, pitches inside the zone only (|ins|<.7, z 1.7-3.3):',T([o.dvT[(o.k==j)&(o.ins.abs()<.7)&o.z.between(1.7,3.3)].mean() for j in range(12)],'%+.2f'),'| share in zone',T([100*((o.ins.abs()<.7)&o.z.between(1.7,3.3))[o.k==j].mean() for j in range(12)],'%.0f'))
print(' own-mean-less bat speed by step:',T([o.own[o.k==j].mean() for j in range(12)],'%+.2f'))
