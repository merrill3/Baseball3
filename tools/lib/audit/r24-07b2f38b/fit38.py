# 7b2f38b (707b): fail and failP by plan.md's arithmetic, from t12b and its null pooled; writes arms/t13.json.   python3 -I -W ignore fit38.py
import os,sys,json; H=os.path.dirname(os.path.abspath(sys.argv[0])); sys.path.insert(0,H); from lib38b import *
AR=['t12b','t12bn']; proof(AR); m6=mlb26(); o=pd.concat([FD(ours38(m6,a)) for a in AR],ignore_index=True); L=json.load(open(W+'arms/t12b.json')); E={"four":[.922,.121,.280,.323],"P":[.894,.095,.500,.190]}
for n,k,T,key in (('the four',o.end.between(3,6),.960,'BALL.two.fail'),('pitcher',o.end==1,.905,'BALL.two.failP')):
    g=o[k&o.went]; fl=g.flat==1; own=g.self&g.out2; f=1-(T*len(g)-own.sum())/((g.out2&~own).sum()+fl.sum())
    print('%s: gone %d, out %.2f of 100, carried outs %d, fed outs %d, failures %d, races lost %d, wild feeds %d (%.2f of 100 gone); %s %.4f -> %.4f'%(n,len(g),100*g.out2.mean(),own.sum(),(g.out2&~own).sum(),fl.sum(),g.lostrace.sum(),(k&o.wild).sum(),100*(k&o.wild).sum()/len(g),key,L[key],f)); L[key]=round(float(f),4)
L['BALL.two.err']=E; [json.dump(L,open(p,'w')) for p in (H+'/arms/t13.json',W+'arms/t13.json')]
