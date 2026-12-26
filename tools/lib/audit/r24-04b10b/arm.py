# The lever file: PITCH.miss and CPU.pitch.place out of MLB's places (mlb.py) and a few numbers.   python3 arm.py PLACES.json OUT.json [KEY=VALUE ..]
import json,sys
C=json.load(open(sys.argv[1])); T='FF SI FC SL ST CU CH FS'.split(); o={k:json.loads(v) for k,v in (a.split('=',1) for a in sys.argv[3:])}
whole=C['whole']; C=C['at']
miss=dict(zip(T,([.80,.53],[.79,.52],[.84,.49],[.93,.51],[.98,.53],[1.06,.52],[.93,.52],[.98,.52])))      # 523c, before the hidden targets are taken off
low={'FF':[.76,.46]}; cut=o.pop('cut',.02); g=o.pop('grow',[1,1]); S=o.pop('scale',{})
if o.pop('B',0): miss={t:[m[0]*.76/.80,m[1]*.46/.53] for t,m in miss.items()}; cut=0
size={t:[m-cut for m in miss[t]] for t in T}; aim={t:[[round(max(.0025,w*w-m*m)**.5,3) for w in ws] for ws,m in zip(whole[t],size[t])] for t in T}
M={'axis':15,'size':{t:[round(m*k*q,3) for m,k,q in zip(size[t],g,S.get(t,[1,1]))] for t in T},'commandAt':-.037,'command':[.75,.45],'own':[.065,.08],'fade':.003}
W={'at':C,'spread':aim,'axis':15,'commandAt':-.037,'own':{'all':[0,0],'type':[0,0],'side':[0,0],'count':[0,0]},'intent':0,'nibble':0,'first':0,'bury':0,'inside':{'share':0,'count':[1,1],'command':0,'at':[1.6,2.6]}}
for k,v in o.items():
    d=W if k[0]=='W' else M; p=k.split('.')[1:]
    for x in p[:-1]: d=d[x]
    assert p[-1] in d,k; d[p[-1]]=v
json.dump({'PITCH.miss':M,'CPU.pitch.place':W},open(sys.argv[2],'w'))
