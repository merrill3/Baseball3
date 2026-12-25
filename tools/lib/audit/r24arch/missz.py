# How far over (below 0) or under the ball the bat passes, inches, one-inch steps: Savant's own measure (swing timing + miss distance, 2026, whole league) beside a trial season's contact (state.md 510a).   python3 missz.py DIR ARM-SEED
import sys,os,json,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); B=json.load(open(H+'/out/missz.json')); D,n=sys.argv[1:3]; K=np.arange(-4,5); T='FF SI FC SL ST CU CH FS'.split()
def z(y,c,t=''): o=np.zeros(9); [o.__setitem__(r['bin']+4,o[r['bin']+4]+r['n']) for r in B[f'{y}|{c}|{t}']['z'] if -4<=r['bin']<=4]; return o
f=lambda e,w:np.fromfile(f'{D}/{n}.{e}','<f4').reshape(-1,w); q=f('s16',8); w=f('s15',20); b=f('bip',17); s=f('s9',18)
ev=np.round(np.maximum(20,w[:,12]),1).tolist(); la=np.round(np.clip(w[:,11],-80,89),1).tolist(); play=set(); i=0
for x,y in zip(b[:,0].tolist(),b[:,1].tolist()):
    j=i
    while j<min(i+400,len(ev)) and not(abs(ev[j]-x)<.06 and abs(la[j]-y)<.06): j+=1
    if j<min(i+400,len(ev)): play.add(int(w[j,0])); i=j+1
ip=np.array([int(k) in play for k in q[:,0]]); u=q[:,2]*2.7; h=lambda m:np.histogram(u[m],np.arange(-4.5,5))[0].astype(float)
tc=int(np.argmax([np.mean(s[w[:,0].astype(int)-1,c]==w[:,1]) for c in range(18)])); ok=np.mean(s[w[:,0].astype(int)-1,tc]==w[:,1]); ty=s[q[:,0].astype(int)-1,tc]
say=lambda t,v:print('  %-22s'%t,' '.join('%5.1f'%x for x in 100*v/v.sum()),'| mean %5.2f spread %.2f'%((v*K).sum()/v.sum(),np.sqrt((v*K*K).sum()/v.sum()-((v*K).sum()/v.sum())**2)))
print(n,'| types matched %.3f'%ok,'\n  inches                ',' '.join('%5d'%k for k in K))
for c,t,m in((2,'fair',ip),(4,'foul',~ip)): say('MLB 2025 '+t,z(2025,c)); say('MLB 2026 '+t,z(2026,c)); say('ours '+t,h(m))
say('MLB 2026 all hit',z(2026,2)+z(2026,4)); say('ours all hit',h(ip|~ip)); print('  share in play, MLB    ',' '.join('%5.0f'%x for x in 100*z(2026,2)/np.maximum(1,z(2026,2)+z(2026,4)))); print('  share in play, ours   ',' '.join('%5.0f'%x for x in 100*h(ip)/np.maximum(1,h(ip|~ip))))
if ok>.95:
    for t in T:
        if f'2026|2|{t}' in B: k=ty==T.index(t); [say(f'{a} {t} {c}',v) for a,c,v in(('MLB','fair',z(2026,2,t)),('ours','fair',h(ip&k)),('MLB','foul',z(2026,4,t)),('ours','foul',h(~ip&k)),('MLB','all hit',z(2026,2,t)+z(2026,4,t)),('ours','all hit',h(k)))]
