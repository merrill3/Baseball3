# Ours less MLB at like places by strikes, and ground balls less today by type, for the arms of this trial.   python3 gap2.py     from the repo root
import json,sys,numpy as np
D='tools/lib/audit/r24-04b9/out/seasons/'; N=json.load(open('tools/lib/audit/r24-04b9/noise9.json')); T=['FF','SI','FC','SL','ST','CU','CH','FS']
def g(a,r,k='strikes'):
    v=np.sum([json.load(open(f'{D}{a}-{s}.s9.json'))[k] for s in r],0); return np.array([100*(v[:,1]-v[:,2])/v[:,0],100*(v[:,4]-v[:,5])/v[:,3],100*(v[:,6]-v[:,7])/v[:,0]])
w=np.array(N['strikes']['swings'],float); print('weights',(w/w.sum()).round(2))
new=range(329,353); old=range(104,128); mid=range(104,116); late=range(116,128)
for a,h,r in(('m2','jhead',new),('m2','today',mid),('m2','today',late),('try','jhead',new),('jbuild','jhead',new),('m1','jhead',new),('b4','today',mid),('m1','today',mid),('m1','today',late)):
    x=g(a,r); y=g(h,r); print(a,r,'miss/foul/play',x.round(2).tolist(),'play mean',(abs(x[2])@w/(abs(y[2])@w)*100).round(1),'foul',(abs(x[1])@w/(abs(y[1])@w)*100).round(1))
gr=lambda a,r:np.array([[json.load(open(f'{D}{a}-{s}.json'))['types'][t]['ground'] for t in T] for s in r])
u=np.array([np.mean([json.load(open(f'{D}today-{s}.json'))['types'][t]['bip'] for s in old]) for t in T])
print('MLB   34.21 57.03 40.24 43.49 35.6 47.47 51.18 54.85   weights',(u/u.sum()).round(3))
for a,b,r in(('m2','jhead',new),('m2','today',old),('try','jhead',new),('m1','jhead',new),('m1','today',old),('m1','try',new)):
    d=gr(a,r)-gr(b,r); s=u*(np.arange(8)>1); z=d@s/s.sum(); print(a,b,d.mean(0).round(2),'six %.3f (se %.3f)'%(z.mean(),z.std(ddof=1)/len(z)**.5))
