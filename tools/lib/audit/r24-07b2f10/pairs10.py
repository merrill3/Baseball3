# Where pair10.py fits badly (misfit over 100: two kinds of depth, as with the infield in or a bunt watched), scat10.py's reading is taken, which is sound for wide spreads.
# 7b2f10 (654), part 3: one pair a man (deep, across) for BALL.spot.inf from pair10.py's READ: over sides and men on by MLB's low balls, what split10.py says the count, the outs and the bases explain taken off (variances). Writes meas.json (the working arm with it).   python3 -I -W ignore pairs10.py
import re,json,numpy as np,pandas as pd
D=pd.read_pickle('/root/w/pair10-READ.pkl'); PO={'third':5,'short':6,'second':4,'first':3}; ST={'nobody on':'0','first only':'1','others':'27'}; EX={}
for l in open('out/split.txt'):
    m=re.match(r'\s+(nobody on|first only|others)\s+(\w+)\s+v (.) n',l)
    if m: a,d=[float(x) for x in l.split('|')[5].split(';')]; EX[ST[m[1]],PO[m[2]],m[3]=='R']=(a,d)
q=pd.read_pickle('/root/w/q.pkl').reset_index(drop=True); bs=np.fromfile('/root/w/q.f32','f4').reshape(-1,7)[:,5].astype(int); R=(q.stand=='R').values; st=np.where(bs==0,'0',np.where(bs==1,'1','27')); k=np.ones(len(q),bool); W=pd.Series(list(zip(st[k],R[k]))).value_counts(normalize=True)
RD={}
for l in open('out/scat-read.txt'):
    m=re.match(r'\s+(nobody on|first only|others)\s+(\w+)\s+v (\w+)\s+n\s+\d+:\s+([\d.]+) \([\d.]+\);\s+([\d.]+)',l)
    if m: RD[ST[m[1]],PO[m[2]],m[3]=='right']=(float(m[4]),float(m[5]))
out={'P':[7.5,7.5]}; print('weights',{str(i):round(v,3) for i,v in W.items()}); print('left, across; deep: as read, all states | the count, outs and bases off | nobody on only')
for n,p in PO.items():
    S=np.zeros((3,2)); 
    for (s,r),w in W.items(): f=[D[s,p,r,0,k] for k in (1,2)]; f=[dict(a=RD[s,p,r][0],d=RD[s,p,r][1])] if np.mean([x['loss'] for x in f])>100 else f; v=np.array([np.mean([x['a']**2 for x in f]),np.mean([x['d']**2 for x in f])]); e=np.array(EX[s,p,r])**2; S[0]+=w*v; S[1]+=w*np.maximum(v-e,0); S[2]+=w*v*(s=='0')/W[[i for i in W.index if i[0]=='0']].sum()
    q=S**.5; print('  %-6s %.1f; %.1f | %.1f; %.1f | %.1f; %.1f'%(n,*q.ravel())); out[{'third':'3B','short':'SS','second':'2B','first':'1B'}[n]]=[round(q[1,1],1),round(q[1,0],1)]
j=json.load(open('../r24-07b2w/arms/hbfw.json')); j['BALL.spot.inf']=out; json.dump(j,open('meas.json','w')); print(out)
