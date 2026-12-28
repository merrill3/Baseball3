# 7b2g1l step 2: m9's count numbers by class, corrected once by reading m9's own place back against MLB's (place alone; no direction, no gate). Writes meas-m9.json and door-m9.json.   python3 -W ignore back.py
import io,contextlib
src=open('size.py').read().split("out={}")[0].replace("os.path.abspath(__file__)","'%s/x'"%__import__('os').getcwd()); exec(src)
C4=[('fastballs',(0,1)),('cutters',(2,)),('breaking',(3,4)),('offspeed',(5,))]; O=json.load(open(HERE+'/out/size.json')); p8=json.load(open('out/door-m8.json')); PW=.21
d=swings(None,(2024,2025)); d=d[(d.bat_speed>=50)&d.front.notna()&d.ad.notna()].reset_index(drop=True); d['w']=WT[d.balls.clip(0,3).astype(int),d.strikes.clip(0,2).astype(int)]; d['cell']=(d.k*4+(~d.R.astype(bool))*2+(~d.same.astype(bool))*1).astype(int); write(d); mean=[float(d[d.k.isin(k)].w.mean()) for _,k in C4]
def read(x,ks): m=(d.k.isin(ks)&(x.c>0)&x.front.notna()).values; D=d[m]; b,V=reg(x.front.values[m],[D.w.values,D.ins.values,D.z.values,D.gap.values],[D.cell.values,pd.factorize(D.batter)[0]],pd.factorize(D.pitcher)[0],pd.factorize(D.batter)[0]); return b[0],V[0,0]**.5
ML=[read(d,k) for _,k in C4]
def put(n): q=json.load(open('../r24-07b2g1i/out/meas-m8.json')); q['fast']=PW; q['count']=[round(x,3) for x in n]; q['count0']=[round((1.6156-x)*m,3) for x,m in zip(n,mean)]; json.dump(q,open(HERE+'/out/meas-m9.json','w')); globals()['MEAS'].clear(); MEAS.update(q); return setup(p8)
def ours(n): S=put(n); return [np.mean([read(e,k)[0] for e in E]) for E in [[told(d,run({**S,'seed':s},'bk')) for s in (1,2)]] for _,k in C4]
n8=[1.6156]*4; r8=ours(n8); n1=[1.6156*m[0]/r for m,r in zip(ML,r8)]; r1=ours(n1); n2=[a+(m[0]-ra)*(a-b)/(ra-rb) if abs(a-b)>.02 else a for a,b,ra,rb,m in zip(n1,n8,r1,r8,ML)]; r2=ours(n2)
for l,n,r in (('m8\'s',n8,r8),('by proportion',n1,r1),('corrected',n2,r2)): print('  %-14s numbers %s | inches a ms %s'%(l,T(n,'%.3f'),T(r,'%+.3f')))
print('  MLB %s (errors %s); error of the numbers %s'%(T([m[0] for m in ML],'%+.3f'),T([m[1] for m in ML],'%.3f'),T([m[1]*(1.6156-c)/abs(m[0]-r) if abs(m[0]-r)>.03 else np.nan for m,c,r in zip(ML,n2,r8)],'%.2f')))
print('  ms added to keep each class\'s middle',MEAS['count0'],'| speed power',PW); json.dump(p8,open('out/door-m9.json','w'),indent=0)
