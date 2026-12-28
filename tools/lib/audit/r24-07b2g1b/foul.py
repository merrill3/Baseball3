# 7b2g1b part 1.4 and 2.9: which fouls: glanced back or away, or past a line, by the place in front and the gap. MLB's files name no direction for a foul: so (1) hard balls, where the kind is told by the speed alone; (2) the rest by 534's direction rule on MLB's own bats.   python3 -W ignore foul.py [2026]
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2g1'); os.environ.setdefault('X','1')
from rulepy import land; from lib import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); M=mlb(Y); M=M[(M.c>0)&M.ins.notna()&M.z.notna()].reset_index(drop=True); O=ours('r2'); O=O[O.c>0].reset_index(drop=True); O['launch_speed'],O['launch_angle']=O.ev,O.la
print('MLB',Y,'touched %d: fair %.1f, foul with a launch %.1f, foul without %.1f of 100 | ours: fair %.1f, past a line %.1f, glanced %.1f'%(len(M),100*(M.c==2).mean(),100*((M.c==1)&M.launch_angle.notna()).mean(),100*((M.c==1)&M.launch_angle.isna()).mean(),*[100*(O.r==i).mean() for i in (3,2,1)]))
E=np.arange(6,61,6); GG=(('near',[0,1,2]),('4-9',[3,4]),('9 up',[5,6,7,8]))
print('\n## 1. balls hit 95 mph up, launch 0 to 40: fouls of 100, by the place. No glanced ball leaves that fast (it keeps the pitch\'s speed, not the bat\'s), so in MLB each is past a line')
g=M[(M.c==1)&M.launch_speed.notna()]; print('   how sure: MLB\'s fouls, speed with the bat\'s speed r: 95 up %.2f, 85-95 %.2f, 70-85 %.2f; with the pitch\'s: %.2f %.2f %.2f'%(*[np.corrcoef(x.launch_speed,x.bat_speed)[0,1] for x in (g[g.launch_speed>=95],g[g.launch_speed.between(85,95)],g[g.launch_speed.between(70,85)])],*[np.corrcoef(x.launch_speed,x.v)[0,1] for x in (g[g.launch_speed>=95],g[g.launch_speed.between(85,95)],g[g.launch_speed.between(70,85)])]))
for l,gs in GG:
    for n,X in (('MLB',M),('ours',O)):
        e=X[X.g.isin(gs)&(X.launch_speed>=95)&X.launch_angle.between(0,40)]; h=[e[(e.front>=a)&(e.front<a+6)] for a in E]; print('  %-5s %-5s'%(l,n),' '.join('%4.0f'%(100*(x.c==1).mean()) if len(x)>=80 else '   .' for x in h),'| all %.1f'%(100*(e.c==1).mean()),'' if n=='MLB' else '| of them past a line '+' '.join('%4.0f'%(100*(x.r==2).mean()) if len(x)>=80 else '   .' for x in h)+' | all %.1f'%(100*(e.r==2).mean()),'| n %d'%len(e))
print('        places    ',' '.join('%4d'%a for a in E))
# 2. the rule: where each touched ball would land had it stayed in front (four draws a ball), on MLB's own bats
i=(M.launch_angle.notna()&M.launch_speed.notna()&M.aa.notna()&M.ad.notna()&(M.ad.abs()<60)).values; m=M[i].copy(); q=np.mean([np.abs(land(*[m[c].values.astype(float) for c in ('ad','ins','launch_angle','aa','launch_speed','bat_speed','v')],m.R.values,seed=s))<=45 for s in range(8)],axis=0); m['q']=q
hard=m[(m.launch_speed>=95)&m.launch_angle.between(0,40)]; print('\n## 2. the rule against the hard balls (95 up, launch 0 to 40), fouls of 100 by the place: seen, and told by the rule'); h=[hard[(hard.front>=a)&(hard.front<a+6)] for a in E]; print('   seen',' '.join('%4.0f'%(100*(x.c==1).mean()) if len(x)>=80 else '   .' for x in h),'| all %.1f\n   told'%(100*(hard.c==1).mean()),' '.join('%4.0f'%(100*(1-x.q.mean())) if len(x)>=80 else '   .' for x in h),'| all %.1f'%(100*(1-hard.q.mean())))
m['u']=m.launch_angle-m.aa; m['cell']=np.digitize(m.u,[-45,-30,-20,-10,0,10,20,30,45,60])*100+np.digitize(m.front,np.arange(6,60,6))*4+np.digitize(m.launch_speed,[70,85,95]); G=m.groupby('cell'); fair=G.c.transform(lambda x:(x==2).mean()); qq=G.q.transform('mean'); keep=np.clip(fair/qq,0,1); m['past']=np.minimum(keep*(1-qq),1-fair); m['gl']=1-fair-m.past; clipd=(fair>qq).mean()
print('\n## of 100 touched, by the place: fair, past a line, glanced (MLB by the rule: of the balls that stay in front the rule says how many miss the field; the rest of the fouls glanced; fouls without a launch counted as glanced). Cells where more were fair than the rule allows: %.2f'%clipd)
def three(e,w): return 100*np.array([(e.c==2).mean(),e.past.mean(),e.gl.mean()])
for l,gs in GG+(('all',list(range(9))),):
    A=M[M.g.isin(gs)]; e=m[m.g.isin(gs)]; o=O[O.g.isin(gs)]; print('  '+l)
    for n in ('MLB fair','MLB past','MLB glanced','ours fair','ours past','ours glanced','MLB n'):
        r=[]
        for a in list(E)+[None]:
            f=lambda X:X if a is None else X[(X.front>=a)&(X.front<a+6)]
            x,y,z=f(A),f(e),f(o); s=len(y)/max(len(x),1); 
            if len(x)<200: r.append(np.nan); continue
            r.append({'MLB fair':100*(x.c==2).mean(),'MLB past':100*y.past.mean()*s,'MLB glanced':100-100*(x.c==2).mean()-100*y.past.mean()*s,'ours fair':100*(z.r==3).mean(),'ours past':100*(z.r==2).mean(),'ours glanced':100*(z.r==1).mean(),'MLB n':len(x)/1000}[n])
        print('    %-13s'%n,T(r[:-1],'%5.1f'),'| all %.1f'%r[-1])
print('    places       ',' '.join('%5d'%a for a in E))
lo,hi=[100*m.past.mean()*i.mean(),100*(m.past.mean()*i.mean()+ ((M.c==1)&M.launch_angle.isna()).mean())]; print('\n  past a line of 100 touched in MLB: %.1f if every foul without a launch was glanced, %.1f if every one went past a line; ours %.1f'%(lo,hi,100*(O.r==2).mean()))
print('  of balls that stayed in front, foul past a line: MLB %.1f, ours %.1f'%(100*m.past.sum()/(m.past.sum()+(m.c==2).sum()),100*(O.r==2).sum()/((O.r>=2).sum())))
