# 7b2y3c2 (740): 736's reader with y5 beside joined2 and y4, then the cells of the new word read back and the sixteen rows in errors.   python3 -I -W ignore read740.py > out/read740.txt   (after play736.sh joined2 y4 joined2n y4n y5 y5n)
import os,sys; H=os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode=True; P=H+'/../r24-07b2y3c/'; sys.path.insert(0,P); t=open(P+'read736.py').read()
def put(a,b,n=1):
    global t
    assert t.count(a)==n,(a,t.count(a)); t=t.replace(a,b)
put("ARMS=('joined2','y4'); NUL=('joined2n','y4n')","ARMS=('joined2','@4','y5'); NUL=('joined2n','@4n','y5n')"); t=t.replace('y4','y5').replace('@4','y4'); put("if a!='y5n'","if a!='y5n'")
exec(t,globals())
W=json.load(open(H+'/arms/y5.json'))['ERR.drop'].get('outBall')
def num(d,m): # the rate, and the house's error: the larger of counting and the spread over years
    r=1000*m.sum()/len(d); yy=[1000*m[d.y==y].mean() for y in sorted(d.y.unique())]; return r,max(1000*m.sum()**.5/len(d),np.std(yy,ddof=1)/len(yy)**.5)
def cnt(d,m): return sea(d,m)[:2]
print('\n8. INPUT (the new word). Outfield drops of 1,000 fair chances by run and kind: lever | y4 | y5 | y5n')
if W:
    for k in AIR:
        for i,n in enumerate(('under 80','80 or more')):
            q=[z[z.fair.eq(1)&z.pos.ge(7)&z.ball.eq(k)&((z.ft>=80)==bool(i))] for a,z in Z.items() if a!='joined2']; print('  %-4s %-10s %.2f | '%(k,n,1000*D['out'][i]*W['popup' if k=='pop' else k][i])+' | '.join(rate(x,x.D) for x in q)+' | share of chances %.3f'%(len(q[1])/(Z['y5'].fair.eq(1)&Z['y5'].pos.ge(7)).sum()))
print('\n9. THE SIXTEEN ROWS, in errors from MLB (both errors in squares): MLB | joined2 | y4 | y5 | y5n'); cand=[(PN[i],[i],AIR) for i in range(3,10)]+[('outfield '+k,[7,8,9],[k]) for k in AIR]; AA=('joined2','y4','y5','y5n'); miss={a:0 for a in AA}; near=('CF','outfield line','outfield fly','outfield pop'); R=[]
for n,q,b in cand: u=c[c.pos.isin(q)&c.ball.isin(b)]; R.append((n,num(u,u.D),{a:num(z[z.pos.isin(q)&z.ball.isin(b)],z[z.pos.isin(q)&z.ball.isin(b)].D) for a,z in Z.items()}))
for n,f in [('missed, first',lambda d:mc(d)&bb(d).eq(1)),('missed, second',lambda d:mc(d)&bb(d).eq(2))]+[('missed, %d out'%i,(lambda i:lambda d:mc(d)&d.o.eq(i))(i)) for i in (0,1,2)]+[('outs lost to drops',lambda d:d.what.eq('drop')&R0(d))]: R.append((n,cnt(M0,f(M0)),{a:cnt(O[a],f(O[a])) for a in AA}))
for n,m,v in R: print('  %-20s %.1f (%.1f)'%(n,*m)+''.join(' | %.1f (%.1f) %+.2f'%(*v[a],(v[a][0]-m[0])/np.hypot(v[a][1],m[1])) for a in AA)+('   near-input' if n in near else ''))
for a in AA: print('  %s: past two errors %s'%(a,', '.join(n for n,m,v in R if abs(v[a][0]-m[0])>2*np.hypot(v[a][1],m[1])) or 'none'))
print('\n10. Assists on a missed catch, as the game log has them: see out/same740.txt')
