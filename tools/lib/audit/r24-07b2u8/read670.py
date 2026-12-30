# 7b2u8: read669.py and Hold's rows. The rows ours beside MLB's (read668.py's, one ruler for both), with STEAL.path and adaptAt, both bases' catchers.   python3 -W ignore read670.py DIR ARM feet SEED .. ; prints; saves DIR/ARM.rows.json (what fit669.py needs) and out/ARM.json
import sys; from emu670 import *; import read668 as R; from read668 import catch,runr,foot,slow,mlb,line
D,arm=sys.argv[1:3]; ft=float(sys.argv[3]); S=[int(x) for x in sys.argv[4:]]; l=None if arm=='who' else lev(arm); t=tries(D,arm,S,l); A={}
def say(k,m,o,note=''):
    if 'istance at the catch, mean' in k or 'distance by catcher' in k: m=(m[0],.2)      # 669a: MLB's own years
    A[k]=[float(x) for x in (*m[:2],*o[:2])]; print(line(k,m,o)+note)
M=mlb(); O=R.ours(t); n=t.groupby('base').out.agg(['size','sum','mean']); print('==== %s, seeds %s: tries thrown on: second %d, caught %.1f; third %d, caught %.1f; runners\' speed %.2f'%(arm,' '.join(map(str,S)),n['size'][1],100*n['mean'][1],n['size'][2],100*n['mean'][2],t.v[t.base==1].mean()))
for k in O: say(k,M[k],O[k])
g=t.gain[t.base==1]; say('gain from try to try, sd',(3.77,.1),(g.std(),.03)); say('gain on tries, second',(10.90,.05),(g.mean(),.03)); say('gain on tries, third',(15.65,.1),(t.gain[t.base==2].mean(),.1))
m3=mlbcat(2); o3=played(t,2); m2=mlbcat(1); o2=played(t,1); say('third: catcher\'s tenth, held',m3['tenth'],o3['tenth']); say('third: a foot at the catch',m3['foot2'],o3['foot2']); say('distance on the catcher\'s time, ft a tenth',m2['dpop'],o2['dpop']); say('third: distance at the catch, mean',(47.2,.2),(t.d[t.base==2].mean(),.1))
if l:
    p2,p3=played(t,1,'pout'),played(t,2,'pout'); print('  the last coin taken out: catcher\'s tenth %.2f, a foot at the catch %.2f; third %.2f, %.2f; caught %.1f, third %.1f'%(p2['tenth'][0],p2['foot2'][0],p3['tenth'][0],p3['foot2'][0],100*t.pout[t.base==1].mean(),100*t.pout[t.base==2].mean()))
    k=t[t.base==1]; q=k.groupby(['y','r']).agg(n=('out','size'),o=('pout','mean'),v=('v','mean')); q=q[q.n>=5]; X=np.column_stack([np.ones(len(q)),q.v]); w=q.n.values*1.; b=wls(X,100*q.o.values,w)[0]; print('  runners of 5 tries or more, chance to be out before the coin, speed held: sd %.2f; caught by thirds of speed so: %s'%(np.average((100*q.o-X@b)**2,weights=w)**.5,' '.join('%.1f'%(100*k.pout[i].mean()) for i in [k.v<=k.v.quantile(1/3),(k.v>k.v.quantile(1/3))&(k.v<=k.v.quantile(2/3)),k.v>k.v.quantile(2/3)])))
L6=__import__('lib662'); o=L6.ours(D,arm,S); c=L6.cells(o); MC=mlbcells(); MW=mlbrows(); W=reader(o,ft); print('-- 659\'s cells and 661\'s rows'); K=CELLS+[('second','all'),('third','all'),('second','outs of 100 tries')]
for k in K: say(' '.join(k),MC[k],c[k])
for k in MW:
    if k in W and k not in ('release','foot','gap','vgap') and 'gain third' not in k and 'spread' not in k: say(k,MW[k],W[k])
x=t[t.base==1].groupby(['y','r']).agg(t=('out','size'),n_cs=('out','sum'),TG=('gain','mean'),T1=('lead','mean'),v=('v','mean')).reset_index().assign(n_init=200); q=caught(x)
for k in ('gain third 1','gain third 2','gain third 3','spread'): say(k+' (the tries\' own gain)',P4[k],(q[k],q[k+' e']))
T=o['Tall']; e=lambda s:(100*s.mean(),100*(s.mean()*(1-s.mean())/len(s))**.5); say('third, every kind of try, caught',(19.1,.9),e(T.out[T.base==2])); say('third with two out, caught (read only)',(12.3,0),e(T.out[(T.base==2)&(T.outs==2)])); say('first and third, caught at second (read only)',(8.4,0),e(T.out[(T.base==1)&(T.occ==5)]))
import hold670; hold670.rows(D,arm,S,t,say)
json.dump(dict(cells={'|'.join(k):[float(v) for v in (MC[k][0],c[k][0])] for k in K},W={k:[float(MW[k][0]),float(W[k][0])] for k in MW if k in W},out={str(b):[float(100*T.out[T.base==b].mean()),float(100*n['mean'][b])] for b in (1,2)}),open('%s/%s.rows.json'%(D,arm),'w')); json.dump(A,open(H+'/out/%s.json'%arm,'w'))
