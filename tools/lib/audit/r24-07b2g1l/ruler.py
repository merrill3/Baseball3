# 7b2g1l step 1b, the ruler: the speed power read on MLB and on the bench's own swings with the bench's own hitter held (size.py held MLB's hitter on ours, whose stance then blurred the place), with and without a slope a kind and a bend with the place.   python3 -W ignore ruler.py
import sys,io,contextlib
src=open('size.py').read().split("out={}")[0].replace("os.path.abspath(__file__)","'%s/x'"%__import__('os').getcwd()); exec(src)
for Y in ((2024,2025),(2026,)):
    d=swings(None,Y); d=d[(d.bat_speed>=50)&d.front.notna()&d.ad.notna()].reset_index(drop=True); d['pr']=(~d.R.astype(bool))*2+(~d.same.astype(bool))*1; d['cell']=d.k*4+d.pr; write(d); q=json.load(open('../r24-07b2g1i/out/meas-m8.json')); ts,tu=np.array(q['turnside']),np.array(q['turnup']); kc=np.where(d.k<2,0,np.where(d.k==2,1,2)); print('##',Y)
    X={'MLB':(d,d.batter)}
    for f in (.55,.13): e=told(d,run({**setup({**json.load(open('out/door-m8.json'))}),'seed':1} if f==.55 else {**(lambda s:(s['levers']['SWING.bat'].update(fast=f),s)[1])(setup(json.load(open('out/door-m8.json')))),'seed':1},'ru')); X['m8, power %.2f'%f]=(e,e.hid.astype(int))
    for l,(x,h) in X.items():
        m=((x.c>0)&x.ad.between(-60,60)&x.front.between(0,60)&d.ins.between(-1.5,1.5)).values; D=d[m]; k_=kc[m]; F=x.front.values[m]-28.8; g=(1+ts[k_]*D.ins.values+tu[k_]*(D.z.values-2.4))*F; lv=np.log(D.v.values/88); hh=pd.factorize(h[m])[0]; base=[D.ins.values,D.z.values-2.4,D.ins.values**2]; G=[D.cell.values.astype(int),hh]; o=[]
        for n,Z in (('one line',[]),('and a bend',[g*F/10]),('own slope a kind',[g*(D.k.values==j) for j in range(1,6)]),('own slope a kind, and a bend',[g*(D.k.values==j) for j in range(1,6)]+[g*F/10])): b,V=reg(x.ad.values[m],[g,g*lv]+Z+base,G,pd.factorize(D.pitcher)[0],hh); o.append('%s %.3f, power %+.2f (%.2f)'%(n,b[0],b[1]/b[0],V[1,1]**.5/b[0])+('; kinds over four-seam %s'%T(b[2:7],'%+.3f') if 'kind' in n else ''))
        print('  %-16s '%l+'\n                   '.join(o))
