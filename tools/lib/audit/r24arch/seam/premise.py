# The architect's premise check for R2.4m (state.md 410). python3 premise.py DIR: DIR/work/c.json (pitches.js) and DIR/spin/sd_YYYY.csv,
# Savant's spin-direction board (leaderboard/spin-direction-pitches?year=YYYY&min=50&pitch_type=ALL&pov=Pit&csv=true).
import csv,json,math,statistics as st,sys
S=sys.argv[1];C=json.load(open(S+'/work/c.json'));B={}
for y in(2024,2025,2026):
  for r in csv.DictReader(open(f'{S}/spin/sd_{y}.csv',encoding='utf-8-sig')):
    try:B[f"{y}|{r['player_id']}|{r['api_pitch_type']}"]=(float(r['hawkeye_measured']),float(r['movement_inferred']),float(r['active_spin']),float(r['alan_active_spin_pct']),float(r['movement_inches']),r['pitch_hand'],int(r['n_pitches']))
    except:pass
w=lambda a:(a+180)%360-180
def cor(p):
  n=len(p)
  if n<8:return None
  x,y=zip(*p);mx,my=st.mean(x),st.mean(y);return round(sum((a-mx)*(b-my)for a,b in p)/math.sqrt(sum((a-mx)**2 for a in x)*sum((b-my)**2 for b in y)),2)
K=[k for k in B if k in C];print('board rows',len(B),'joined',len(K))
for nm,f in(('360-cache axis',lambda c:360-c['ax']),('cache axis',lambda c:c['ax'])):
  e=[abs(w(f(C[k])-B[k][0]))for k in K];print(nm,'vs board measured: median abs',round(st.median(e),2),'p90',round(sorted(e)[int(.9*len(e))],2))
for nm,a,b in(('ivb/hb','hb','iv'),('pfx','px','pz')):
  for sg in(1,-1):
    e=[abs(w((math.degrees(math.atan2(sg*C[k][a],C[k][b]))+180)%360-B[k][1]))for k in K];print('inferred from',nm,sg,'median abs',round(st.median(e),2),'p90',round(sorted(e)[int(.9*len(e))],2))
e=[math.hypot(C[k]['iv'],C[k]['hb'])-B[k][4]for k in K];print('movement_inches - hypot(ivb,hb): median',round(st.median(e),2))
def fit(X,y):
  n=len(X[0]);A=[[sum(r[i]*r[j]for r in X)for j in range(n)]+[sum(r[i]*t for r,t in zip(X,y))]for i in range(n)]
  for i in range(n):
    p=max(range(i,n),key=lambda q:abs(A[q][i]));A[i],A[p]=A[p],A[i]
    for q in range(n):
      if q!=i:
        f=A[q][i]/A[i][i];A[q]=[u-f*v for u,v in zip(A[q],A[i])]
  return[A[i][n]/A[i][i]for i in range(n)]
print('type n | perp inches mean sd y2y | resid (eff,slot,velo) sd y2y | whiff partial r perp | shape,velo,slot,eff held')
for t in'FF SI FC SL ST CU CH FS'.split():
  k=[q for q in K if q.endswith('|'+t)and C[q]['aa']is not None]
  perp={q:math.hypot(C[q]['iv'],C[q]['hb'])*math.sin(math.radians(w(B[q][1]-B[q][0])))*(1 if B[q][5]=='R'else-1)for q in k}
  if len(k)<40:print(t,len(k));continue
  def res(Q,y,cols):
    X=[[1]+[c(q)for c in cols]for q in Q];mu=[st.mean(z)for z in zip(*X)];X=[[1]+[a-b for a,b in zip(r[1:],mu[1:])]for r in X]
    b=fit(X,[y[q]for q in Q]);return{q:y[q]-sum(u*v for u,v in zip(b,r))for q,r in zip(Q,X)}
  base=[lambda q:B[q][2],lambda q:C[q]['aa'],lambda q:C[q]['aa']**2,lambda q:C[q]['v']]
  rs=res(k,perp,base);yy=lambda d:cor([(d[q],d[p])for q in k for p in[str(int(q[:4])-1)+q[4:]]if p in d])
  h=[q for q in k if C[q]['wh']is not None];sh=base+[lambda q:C[q]['iv'],lambda q:C[q]['hb']]
  a=res(h,perp,sh);b=res(h,{q:C[q]['wh']for q in h},sh)
  v=list(perp.values());print(t,len(k),'|',round(st.mean(v),1),round(st.pstdev(v),1),yy(perp),'|',round(st.pstdev(rs.values()),1),yy(rs),'|',len(h),cor([(a[q],b[q])for q in h]))
