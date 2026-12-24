# One refit of the zone tables toward MLB (count and type), as fit.py does.   python3 -I step.py TARGETS.json LEV.json OUT.json SIM.json ...
import sys, json, numpy as np
J=json.load(open(sys.argv[1]));L=json.load(open(sys.argv[2]));R=[json.load(open(f)) for f in sys.argv[4:]];T=['FF','SI','FC','SL','ST','CU','CH','FS']
s=lambda k,f:sum(np.array([[c[f] for c in r] for r in x[k]]).sum(0) for x in R); c=100*s('cnt','zone')/s('cnt','n')-np.array(list(J['4 zone % by count']['target'].values())); n=s('beh','n'); b=100*s('beh','zone')/n-np.array([J['5 zone % behind by type'][t]['target'] for t in T]); b-=(n*b).sum()/n.sum()
L['CPU.pitch.zone']=(np.array(L['CPU.pitch.zone'])-c.reshape(4,3)/57).round(4).tolist(); L['CPU.pitch.zoneType']={t:round(L['CPU.pitch.zoneType'][t]-b[i]/57,4) for i,t in enumerate(T)}; json.dump(L,open(sys.argv[3],'w'),indent=1)
