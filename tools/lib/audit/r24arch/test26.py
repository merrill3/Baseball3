# The architect's tests of outside answer 26 on Savant's public tables. Counts only.
import csv,math,sys
def ols(X,y,w):
    # weighted least squares, returns coefs and standard errors (X includes the constant)
    k=len(X[0]); A=[[sum(w[i]*X[i][a]*X[i][b] for i in range(len(y))) for b in range(k)] for a in range(k)]
    v=[sum(w[i]*X[i][a]*y[i] for i in range(len(y))) for a in range(k)]
    M=[r[:]+[1.0 if i==j else 0.0 for j in range(k)] for i,r in enumerate(A)]
    for c in range(k):
        p=max(range(c,k),key=lambda r:abs(M[r][c])); M[c],M[p]=M[p],M[c]; d=M[c][c]; M[c]=[x/d for x in M[c]]
        for r in range(k):
            if r!=c: f=M[r][c]; M[r]=[x-f*z for x,z in zip(M[r],M[c])]
    inv=[r[k:] for r in M]; b=[sum(inv[a][j]*v[j] for j in range(k)) for a in range(k)]
    res=sum(w[i]*(y[i]-sum(b[a]*X[i][a] for a in range(k)))**2 for i in range(len(y)))/(len(y)-k)
    return b,[math.sqrt(res*inv[a][a]) for a in range(k)]
def corr(a,b,w):
    W=sum(w); ma=sum(x*z for x,z in zip(a,w))/W; mb=sum(x*z for x,z in zip(b,w))/W
    return sum(z*(x-ma)*(y-mb) for x,y,z in zip(a,b,w))/math.sqrt(sum(z*(x-ma)**2 for x,z in zip(a,w))*sum(z*(y-mb)**2 for y,z in zip(b,w)))
print('A. Catchers (15 tries or more), second base: does the slope on the catcher\'s time change once the runner\'s distance at the catch and the runners\' speed are held?')
R=[]
for y in ('2024','2025'):
    for r in csv.DictReader(open('sv3/cat-%s.csv'%y,encoding='utf-8-sig')):
        try: n=float(r['sb_attempts']); cs=float(r['n_cs']); pop=float(r['pop_time']); d=float(r['runner_distance_from_second']); sp=float(r['seasonal_runner_speed']); ex=float(r['exchange_time']); arm=float(r['arm_strength']); acc=float(r['n_xcs_with_accuracy_over_xcs']); est=float(r['est_cs_pct'])
        except: continue
        if n>=15: R.append(dict(n=n,cs=cs/n,pop=pop,d=d,sp=sp,ex=ex,arm=arm,acc=acc/n,est=est,y=y))
w=[r['n'] for r in R]; N=sum(w)
print('  catcher-seasons %d, tries %d; runner\'s distance from second at the catch, weighted mean %.1f ft; runners\' speed %.2f'%(len(R),N,sum(r['d']*r['n'] for r in R)/N,sum(r['sp']*r['n'] for r in R)/N))
g=lambda k:[r[k] for r in R]
print('  correlations with the catcher\'s time: runner\'s distance %.2f, runners\' speed %.2f, accuracy part %.2f; expected caught %.2f'%(corr(g('pop'),g('d'),w),corr(g('pop'),g('sp'),w),corr(g('pop'),g('acc'),w),corr(g('pop'),g('est'),w)))
b,se=ols([[1,r['pop']] for r in R],g('cs'),w); print('  alone: a tenth slower %.1f (%.1f) caught of 100'%(10*b[1],10*se[1]))
b,se=ols([[1,r['pop'],r['d']] for r in R],g('cs'),w); print('  + distance: a tenth %.1f (%.1f); a foot farther from second %.1f (%.1f)'%(10*b[1],10*se[1],100*b[2],100*se[2]))
b,se=ols([[1,r['pop'],r['d'],r['sp']] for r in R],g('cs'),w); print('  + distance + speed: a tenth %.1f (%.1f); a foot %.1f (%.1f); a ft/s %.1f (%.1f)'%(10*b[1],10*se[1],100*b[2],100*se[2],100*b[3],100*se[3]))
b,se=ols([[1,r['pop'],r['d'],r['sp'],r['acc']] for r in R],g('cs'),w); print('  + accuracy part: a tenth %.1f (%.1f); accuracy (per try) %.1f (%.1f)'%(10*b[1],10*se[1],b[4],se[4]))
b,se=ols([[1,r['pop']] for r in R],g('d'),w); print('  runner\'s distance at the catch on the catcher\'s time: %.2f ft (%.2f) a tenth slower'%(b[1]/10,se[1]/10))
b,se=ols([[1,r['pop']] for r in R],g('sp'),w); print('  runners\' speed on the catcher\'s time: %.3f ft/s (%.3f) a tenth slower'%(b[1]/10,se[1]/10))
ds=sorted(g('d')); print('  distance at the catch by catcher, 10th 50th 90th: %.1f %.1f %.1f'%(ds[int(.1*(len(ds)-1))],ds[len(ds)//2],ds[int(.9*(len(ds)-1))]))
print('B. Runners: the lasting foot, with and without sprint speed (gain on tries of second in the OTHER season; 5 tries or more in each)')
sp={}
for y in ('2024','2025'):
    for r in csv.DictReader(open('/root/w/sprint-%s.csv'%y,encoding='utf-8-sig')):
        try: sp[(r['player_id'],y)]=float(r['sprint_speed'])
        except: pass
D={}
for y in ('2024','2025'):
    for r in csv.DictReader(open('sv2/bs%s.csv'%y,encoding='utf-8-sig')):
        if r.get('key_target_base','2B') not in ('2B','2b','2'): continue
        try: n=float(r['n_sb'])+float(r['n_cs']); cs=float(r['n_cs']); gn=float(r['r_sec_minus_prim_lead_sbx'])
        except: continue
        if n>=5: D[(r['player_id'],y)]=(n,cs/n,gn)
P=[]
for (pid,y),(n,cs,gn) in D.items():
    o='2025' if y=='2024' else '2024'
    if (pid,o) in D and (pid,y) in sp: P.append((n,cs,D[(pid,o)][2],sp[(pid,y)],gn))
w=[p[0] for p in P]; print('  runner-seasons %d, tries %d; correlation of speed with the other season\'s gain %.2f, with the same season\'s %.2f'%(len(P),sum(w),corr([p[3] for p in P],[p[2] for p in P],w),corr([p[3] for p in P],[p[4] for p in P],w)))
b,se=ols([[1,p[2]] for p in P],[p[1] for p in P],w); print('  other season\'s foot alone: %.2f (%.2f) caught of 100'%(100*b[1],100*se[1]))
b,se=ols([[1,p[2],p[3]] for p in P],[p[1] for p in P],w); print('  with speed held: a foot %.2f (%.2f); a ft/s %.2f (%.2f)'%(100*b[1],100*se[1],100*b[2],100*se[2]))
b,se=ols([[1,p[4]] for p in P],[p[1] for p in P],w); print('  same season\'s foot alone: %.2f (%.2f)'%(100*b[1],100*se[1]))
b,se=ols([[1,p[4],p[3]] for p in P],[p[1] for p in P],w); print('  same season\'s foot, speed held: %.2f (%.2f); a ft/s %.2f (%.2f)'%(100*b[1],100*se[1],100*b[2],100*se[2]))
