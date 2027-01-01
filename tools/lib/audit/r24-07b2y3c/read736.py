# 7b2y3c (736): y4 beside joined2 and the null copies on 631 to 634, and MLB. Inputs first, then the rows that aren't.   python3 -I -W ignore read736.py > out/read736.txt   (after play736.sh joined2 y4 joined2n y4n; 729's lib729.py is read from the mirror with its paths turned to /root/w/r736; keeps its packed rows at /root/w/o736-*.pkl)
import sys,os,json; H=os.path.dirname(os.path.abspath(__file__)); A='/root/w/m/tools/lib/audit/r24-07b2y3a/'; sys.path.insert(0,A); sys.path.insert(1,H)
L=open(A+'lib729.py').read(); 
for a,b in (("/root/w/r729/","/root/w/r736/"),("/root/w/o729-","/root/w/o736-"),("R.append(dict(y=s,","R.append(dict(y=s,cv=x.get('cv'),fair=x.get('fair'),hands=x.get('hands'),")): assert L.count(a)==1,(a,L.count(a)); L=L.replace(a,b)
g={'__file__':A+'lib729.py','__name__':'lib736'}; exec(L,g); globals().update({k:v for k,v in g.items() if not k.startswith('__') and k!='H'})
from shares736 import side,tracked,SIDE,AIR
ARMS=('joined2','y4'); NUL=('joined2n','y4n'); M=mlb(); O={}; GM={}
for a in ARMS+NUL:
    q=[]
    for s in S:
        for l in open('/root/w/r736/%s-%d.ev'%(a,s)):
            if l.startswith('{"k":"game"'): x=json.loads(l); q.append((s,sum(x['hr']),x['runs'],x['er']))
    GM[a]=pd.DataFrame(q,columns='y hits runs er'.split())
    o=ours(a); m=o.what.eq('wild')&o.by.ne(o.pos); o.loc[m,'what']='catch'; O[a]=o
proof(M,O); M0=M; M,c=side(M); NG=M0.game_pk.nunique()
def sea(o,m): n=o[m].groupby('y').size(); f=2430/o.groupby('y').game_pk.nunique(); n=(n.reindex(f.index).fillna(0)*f); return n.mean(),max(np.std(n,ddof=1),n.mean()**.5)/len(n)**.5,' '.join('%.0f'%v for v in n)
def p(o,m): return '%.0f (%.0f) [%s]'%sea(o,m)
print('\n1. INPUT. Missed catches, of 1,000 first throws in time (out or missed), not a feed two.err rules: lever x Hands of those covering | got; a season')
E4=json.load(open(H+'/arms/y4.json'))['ERR.catch']; o=O['y4']; t=o[o.k0.eq('g')&o.b.notna()&o.car.eq(0)&(o.foul==0)].copy(); t['X']=t.what.eq('catch'); fed=t.b.eq(2)&t.o.lt(2)&t.pos.isin([1,3,4,5,6]); t=t[~fed&(t.X|(t.made>0))]
exp=0
for b in (1,2,3,4):
    for v in sorted(t[t.b.eq(b)].cv.unique()): q=t[t.b.eq(b)&t.cv.eq(v)]; e=E4[str(b)]; e=e if not isinstance(e,dict) else e[v]; exp+=e*len(q)*2430/o.game_pk.nunique(); print('  base %d %-3s lever %.1f | %s | %.0f throws and %.1f missed a season; at the lever %.1f'%(b,v,1000*e,rate(q,q.X),len(q)*2430/o.game_pk.nunique(),q.X.sum()*2430/o.game_pk.nunique(),e*len(q)*2430/o.game_pk.nunique()))
# the same with the mean Hands of each position's fielders (weighed by their balls) and y4n's draws beside y4's
HD={n:O['y4'][O['y4'].pos.eq(NP[n])&O['y4'].hands.notna()].hands.mean() for n in PN.values()}; print('  mean Hands multiplier: '+', '.join('%s %.2f'%k for k in HD.items()))
tot=[0,0,0]
for a in ('y4','y4n'):
    d=O[a]; u=d[d.k0.eq('g')&d.b.notna()&d.car.eq(0)&(d.foul==0)].copy(); u['X']=u.what.eq('catch'); u=u[~(u.b.eq(2)&u.o.lt(2)&u.pos.isin([1,3,4,5,6]))&(u.X|(u.made>0))]; e=np.array([(E4[str(int(b))] if not isinstance(E4[str(int(b))],dict) else E4[str(int(b))][v])*HD[v] for b,v in zip(u.b,u.cv)]); tot[0]+=u.X.sum(); tot[1]+=e.sum()
    print('  %s: missed %d, lever x mean Hands %.0f, %+.1f errors; by who: %s'%(a,u.X.sum(),e.sum(),(u.X.sum()-e.sum())/e.sum()**.5,', '.join('%s %d for %.0f'%(v,u[u.cv.eq(v)].X.sum(),e[u.cv.eq(v).values].sum()) for v in ('P','C','1B','2B','SS'))))
print('  together %d for %.0f, %+.1f errors'%(tot[0],tot[1],(tot[0]-tot[1])/tot[1]**.5))
print('  all %.0f a season, the lever on those throws %.0f'%(sea(o,o.what.eq('catch'))[0],exp))
print('  by who covers, a season: MLB | the new word | the covering man on a failed feed (two.err, in joined2 too) | both')
fc=lambda o:o.what.eq('feed')&o.by.ne(o.pos)
for w in ('P','C','1B','2B','3B','SS'): n=NP[w]; a=sea(o,o.what.eq('catch')&o.by.eq(n))[0]; f=sea(o,fc(o)&o.by.eq(n))[0]; print('   %-3s %.0f | %.0f | %.0f (joined2 %.0f) | %s'%(w,sea(M0,~M0.bunt&M0.what.eq('catch')&M0.by.eq(n))[0],a,f,sea(O['joined2'],fc(O['joined2'])&O['joined2'].by.eq(n))[0],p(o,(o.what.eq('catch')|fc(o))&o.by.eq(n))))
print('   all %s | %s | %s'%(p(M0,~M0.bunt&M0.what.eq('catch')),p(o,o.what.eq('catch')),p(o,fc(o))))
print('\n2. INPUT. Drops, fair balls 10 degrees up, of 1,000 caught or dropped: MLB | joined2 | y4 | y4n')
Z={}
for a in ARMS+('y4n',): z=O[a]; z=z[z.k0.eq('a')&(z.foul==0)&z.ball.isin(AIR)].copy(); z['D']=z.what.eq('drop'); z['ft']=np.hypot(*(np.array(z.p.tolist(),float)-np.array(z.st.tolist(),float)).T); Z[a]=z
D=json.load(open(H+'/arms/y4.json'))['ERR.drop']
for n,f,m in [('outfield under 80 ft',lambda z:z.pos.ge(7)&(z.ft<80),D['out'][0]),('outfield 80 ft or more',lambda z:z.pos.ge(7)&(z.ft>=80),D['out'][1])]+[('infield '+b,(lambda b:lambda z:z.pos.le(6)&z.ball.eq(b))(b),D['inf']['popup' if b=='pop' else b]) for b in AIR]:
    print('  %-24s %.1f | '%(n,1000*m)+' | '.join(rate(z[f(z)&z.fair.eq(1)],z[f(z)&z.fair.eq(1)].D) for z in Z.values()))
def line(n,f): print('  %-26s MLB %s'%(n,p(M0,f(M0)))+''.join(' | %s %s'%(a,p(O[a],f(O[a]))) for a in ARMS))
print('\n3. NOT INPUTS. Outs lost to errors, a season')
LO=('fumble','wild','feed','catch','drop'); R0=lambda d:d.what.isin(LO)&~(d.bunt if 'bunt' in d else False)
line('all',R0)
for w in LO: line(w,lambda d:d.what.eq(w)&R0(d))
ah=lambda d:R0(d)&((d.b1>1) if 'b1' in d else (d.what.eq('feed')|(d.what.isin(['wild','catch'])&(d.b>1)))); line('a man ahead of the batter',ah); line('the batter\'s own',lambda d:R0(d)&~ah(d))
for a in NUL: print('    %s all %s'%(a,p(O[a],R0(O[a]))))
print('\n4. NOT INPUTS. Drops of 1,000, foul catches in, as 729: by man, by ball')
for n,q,b in [(PN[i],[i],AIR) for i in range(3,10)]+[(t+' '+k,s,[k]) for t,s in SIDE for k in AIR]+[(t,s,AIR) for t,s in SIDE]:
    d=c[c.pos.isin(q)&c.ball.isin(b)]; print('  %-14s MLB %s'%(n,rate(d,d.D))+''.join(' | %s %s; %.0f'%(a,rate(z[z.pos.isin(q)&z.ball.isin(b)],z[z.pos.isin(q)&z.ball.isin(b)].D),z[z.pos.isin(q)&z.ball.isin(b)].D.sum()*2430/O[a].game_pk.nunique()) for a,z in Z.items() if a!='y4n'))
print('\n5. NOT INPUTS. Missed catches by base and by outs, a season (MLB: all its 87; ours both words)')
mc=lambda d:(d.what.eq('catch')&~d.bunt) if 'bunt' in d else d.what.eq('catch')|fc(d); bb=lambda d:d.b1 if 'b1' in d else d.b
for i in (1,2,3,4): line('base %d'%i,lambda d:mc(d)&bb(d).eq(i))
for i in (0,1,2): line('%d out'%i,lambda d:mc(d)&d.o.eq(i))
print('\n6. Read only (the next step\'s): where men end, of 100: batter at 2 or better; the man on first two bases or more [n]')
for n,f in (('missed catch',lambda d:d.what.eq('catch')),('outfield drop',lambda d:d.what.eq('drop')&d.by.ge(7)),('infield drop',lambda d:d.what.eq('drop')&d.by.le(6))):
    s=[]
    for a,d in [('MLB',M0[~M0.bunt])]+[(a,O[a]) for a in ARMS]:
        q=d[f(d)]; u=q[(q.occ.astype(int)&1)>0]
        if len(q): s.append('%s %.0f, %.0f [%d, %d]'%(a,100*q.bt.astype(float).ge(2).mean(),100*u.r1.astype(float).ge(3).mean(),len(q),len(u)))
    print('  %-14s '%n+' | '.join(s))
print('\n7. Level rows, a team-game')
def per(o,m): v=[x.sum()/2/o[o.y==y].game_pk.nunique() for y,x in m.groupby(o.y)]; return '%.3f (%.3f)'%(np.mean(v),np.std(v,ddof=1)/len(v)**.5)
print('  reached on an error: MLB %s'%per(M0,M0.roe)+''.join(' | %s %s'%(a,per(o,o.roe)) for a,o in O.items())); print('  plays with an error, no bunts:  MLB %s'%per(M0,M0.E.notna()&~M0.bunt)+''.join(' | %s %s'%(a,per(o,o.err.notna()&(o.foul==0))) for a,o in O.items()))
for k,f in (('runs',lambda q:q.runs.mean()/2),('hits',lambda q:q.hits.mean()/2),('earned share',lambda q:q.er.sum()/q.runs.sum())):
    v={a:np.array([f(q) for _,q in GM[a].groupby('y')]) for a in GM}; d=lambda a,b:'%+.3f (%.3f) [%s]'%((v[a]-v[b]).mean(),(v[a]-v[b]).std(ddof=1)/2,' '.join('%+.3f'%x for x in v[a]-v[b]))
    print('  %-12s '%k+' | '.join('%s %.3f'%(a,v[a].mean()) for a in v)); print('      y4 less joined2 %s | the null copies: joined2n less joined2 %s, y4n less y4 %s, y4n less joined2n %s'%(d('y4','joined2'),d('joined2n','joined2'),d('y4n','y4'),d('y4n','joined2n')))
