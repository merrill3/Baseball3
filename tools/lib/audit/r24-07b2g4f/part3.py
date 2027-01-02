# 7b2g4f part 3: the bat's speed by depth, inside a batter.   python3 -I -B -W ignore part3.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib750 import *
D=[(n,q[q[['bs','dep','ins','mph','z']].notna().all(axis=1)&(q.bs>=50)].reset_index(drop=True)) for n,q in sides()]
for n,q in D: q['b']=np.digitize(q.dep,CUT); q['side']=np.digitize(q.ins,SC); q['v']=np.digitize(q.mph,[86,93])
def sl(q,mlb_,yr=True):
    a=q[q.b.between(1,4)]; b,e,Y=fit(a.bs,[a.dep.values],a.unit,a.cl,mlb_); ys=[fit(a.bs[a.y==y],[a.dep.values[a.y==y]],a.unit[a.y==y],a.cl[a.y==y],True)[0][0] for y in sorted(a.y.unique())] if yr else []; return '%+.3f (%.3f) [%s] n %d%s'%(b[0],e[0],' '.join('%+.2f'%x for x in ys),len(a),th(len(a)))
x=D[0][1]; mid=x.ff&(x.mph>=92)&(x.ins.abs()<.4)&x.z.between(2,3)
print('PROOF, MLB four-seamers 92 up, middle, under two strikes: fair (and speed tracked)',sl(x[mid&(x.st<2)&x.fair&x.ev.notna()]  ,True),'(wanted +.315) | with fouls',sl(x[mid&(x.st<2)],True),'| all counts, with fouls',sl(x[mid],True))
x=D[1][1]; print('ours, four-seamers 92 up, middle, all counts: fair',sl(x[x.ff&(x.mph>=92)&(x.ins.abs()<.4)&x.z.between(2,3)&x.fair],False),'| all touched',sl(x[x.ff&(x.mph>=92)&(x.ins.abs()<.4)&x.z.between(2,3)],False))
VN=('under 86','86 to 93','93 up')
print('\nmph an inch, bands 2 to 5, inside units (error) [years or seasons]')
for n,q in D:
    print(n,'all',sl(q,n=='MLB'))
    for s in range(3): print('  %-8s'%SN[s],'all speeds',sl(q[q.side==s],n=='MLB'),*['| %s %s'%(VN[v],sl(q[(q.side==s)&(q.v==v)],n=='MLB',False)) for v in range(3)])
    for v in range(3): print('  all sides',VN[v],sl(q[q.v==v],n=='MLB'))
ED=np.arange(12,49,3)
def means(q,mlb_): return [ce(q.bs[q.k==j],q.cl[q.k==j],mlb_) for j in range(12)]
for n,q in D: q['k']=np.digitize(q.dep,ED)-1; g=pd.factorize(q.unit)[0]; q['own']=dm(q.bs.values[:,None],g,g.max()+1)[:,0]
print('\nplain means by 3-inch step from 12 (error)')
for t,f in [('all',lambda q:q.bs>0)]+[(SN[s],lambda q,s=s:q.side==s) for s in range(3)]+[(VN[v],lambda q,v=v:q.v==v) for v in range(3)]:
    for n,q in D: a=q[f(q)]; r=means(a,n=='MLB'); print('%-8s %-5s'%(t,n),' '.join('%.1f(%.1f)%s'%(v,e,th(c)) for v,e,c in r),'| 36 to 42 less 12 to 18: %.1f'%(a.bs[a.dep.between(36,42)].mean()-a.bs[a.dep.between(12,18)].mean()))
print('\nspread by step: SD | 10th | 90th | SD inside units')
for t,f in [('all',lambda q:q.bs>0)]+[(SN[s],lambda q,s=s:q.side==s) for s in range(3)]:
    for n,q in D:
        a=q[f(q)]; G=[a[a.k==j] for j in range(12)]; print('%-8s %-5s SD'%(t,n),T([x.bs.std() for x in G]),'| 10th',T([np.percentile(x.bs,10) for x in G]),'| 90th',T([np.percentile(x.bs,90) for x in G]),'| inside SD',T([x.own.std() for x in G]))
        if t=='all': print('      n',[len(x) for x in G],'| SD over seasons or years',' '.join('%.2f'%(pd.Series([x.bs[x.y==y].std() for y in x.y.unique()]).std()/np.sqrt(x.y.nunique())) for x in G))
print('\ninside units: mean of own-mean-less speed by step'); [print(n,T([q.own[q.k==j].mean() for j in range(12)])) for n,q in D]
