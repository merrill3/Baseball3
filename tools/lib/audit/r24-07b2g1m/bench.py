# 7b2g1m part 4 and the proof tables: r1 and m9 on the bench, the same MLB swings, r1's own hitters.   DUMP=dump of r1 python3 -W ignore bench.py [2026]
import os,sys; HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE+'/../r24-07b2g1b'); sys.path.insert(0,'.'); from door import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); ND=3 if 2026 in Y else 6; F=swings(None,Y).sample(frac=1,random_state=900).reset_index(drop=True); MEAS.clear(); MEAS.update(json.load(open(HERE+'/../r24-07b2g1l/out/meas-m9.json'))); M9=setup(json.load(open('out/door-m8.json')))
B1=json.load(open(HERE+'/../r24-07b2p2/arms/r1.json')); ST={'r1':{'levers':B1},'m9':{**M9,'levers':{**B1,**M9['levers']}}}; PR=['RvR','RvL','LvL','LvR']; Q=[.1,.25,.5,.75,.9]; NTY='FF SI FC SL ST CU CH FS'.split()
def cut(e,bat,ev,la): sq=ev/(1.23*bat+.2116*e.v); return dict(sq=100*(sq[(e.c==2)]>=.8).mean(),sqs=100*((sq>=.8)&(e.c>0)).sum()/len(e))
R={n:[] for n in ('MLB','r1','m9')}; TB={n:[] for n in ('MLB','r1','m9')}
def one(e,ty,real,d):
    o={}; bat=d.bat_speed if real else e.bat; ev=d.launch_speed if real else e.ev; la=d.launch_angle if real else e.la
    for j,n in [(j,n) for j,n in enumerate(NTY)]+[(-1,'all')]:
        i=(ty==j) if j>=0 else np.ones(len(e),bool); x=e[i]; f=(x.c==2).values; v=ev[i].values[f]; l=la[i].values[f]; q=ev[i].values/(1.23*bat[i].values+.2116*x.v.values); ok=f&np.isfinite(q)
        o[n]=[100*(x.c==0).mean(),100*(x.c==1).mean(),100*f.mean(),100*(x.c==1).sum()/(x.c>0).sum(),100*(q[ok]>=.8).mean(),*np.nanquantile(v,[.1,.5,.9]),100*np.nanmean(v>=95),*np.nanquantile(l,[.1,.5,.9]),100*np.nanmean(l<10),100*np.nanmean(l>50)]
    return pd.DataFrame(o,index='misses fouls fair foul/touched squared ev10 ev50 ev90 ev95up la10 la50 la90 la<10 la>50'.split())
def tab(e):
    o={}; pr=((~e.R)*2+(~e.same.astype(bool))*1).values
    for k in range(6):
        for p in range(4):
            x=e[(e.k==k)&(pr==p)&(e.c>0)]
            if len(x)<400: continue
            for c in ('ad','front','off','ev'): o[KD[k],PR[p],c]=[*x[c].dropna().quantile(Q)] if c in x and x[c].notna().sum()>300 else [np.nan]*5
    return pd.DataFrame(o,index=[10,25,50,75,90]).T
for q in range(ND):
    d=F.iloc[q*100000:(q+1)*100000].reset_index(drop=True); write(d); ty=np.array(d.pitch_type.map(TM)); R['MLB'].append(one(d,ty,True,d)); m=d[d.bat_speed>=50].copy(); m['ev']=m.launch_speed; TB['MLB'].append(tab(m))
    for n in ST: e=told(d,run({**ST[n],'seed':2000+q},'pm')); R[n].append(one(e,ty,False,d)); TB[n].append(tab(e[(e.bat>=50)]))
av=lambda L:sum(L)/len(L); sd=lambda L:np.sqrt(sum((x-av(L))**2 for x in L)/(len(L)-1)); pd.set_option('display.width',250,'display.max_columns',30,'display.max_rows',999)
for n in R: print('\n## %s %s, bench, %d draws of 100,000 swings'%(n,Y,ND)); print(av(R[n]).round(2).to_string())
print('\n## m9 less r1'); print((av(R['m9'])-av(R['r1'])).round(2).to_string()); print('\n## one draw moves (m9)'); print(sd(R['m9']).round(2).to_string())
t=av(TB['m9']); s=sd(TB['m9']); u=av(TB['r1']); mm=av(TB['MLB']); print('\n## touched balls, m9 on the bench: 10 25 50 75 90 (one draw of 100,000 moves) | r1 | MLB')
for i in t.index: print('%-10s %-4s %-6s %s | (%s) | %s | %s'%(*i,T(t.loc[i],'%7.2f'),T(s.loc[i],'%4.2f'),T(u.loc[i],'%7.2f'),T(mm.loc[i],"%7.2f") if i[2]!="off" and i in mm.index else "not read"))
