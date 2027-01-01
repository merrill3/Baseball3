# 7b2g4d (737) part 0: counts by the game's own log, and by routes. MLB's totals: the league's own team totals (/root/w/mlbtot.json, totals.sh).
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib737 import *
K=['pitches','swings','misses','fouls','in play','bat on ball','foul of 100 touched','swings of 100 pitches','misses of 100 swings']
def row(g,p,s,m,f,x): return [p/g,s/g,m/g,f/g,x/g,(f+x)/g,100*f/(f+x),100*s/p,100*m/s]
def show(n,v): v=np.array(v); print('%-9s'%n,' | '.join('%.1f (%.1f)'%(a,b) for a,b in zip(v.mean(0),v.std(0,ddof=1)/np.sqrt(len(v)))))
print(' '*9,' | '.join(K))
if os.path.exists(W+'/mlbtot.json'): show('MLB',[row(*v) for v in json.load(open(W+'/mlbtot.json')).values()])
for a in ('joined','off'):
    L=[json.load(open(P+'%s-%d.json'%(a,s))) for s in SEEDS]
    show(a,[row(c['games'],c['pitches'],c['swings'],c['r'].get('S',0),c['r'].get('F',0),c['r'].get('X',0)) for c in L]); print('   other results of a swing',[{k:v for k,v in c['r'].items() if k not in 'SFX'} for c in L],'bunts',[c['bunt'] for c in L],'half innings a game %.1f'%np.mean([c['half']/c['games'] for c in L]))
    print('   by route a game (glanced, backward, beaten down, uncaught in foul ground, dropped fly; fair, foul fly caught):',T([np.mean([c['routes'].get(str(r),0)/c['games'] for c in L]) for r in range(1,8)],'%.2f'),'| log fouls less routes 1 to 5:',[c['r']['F']-sum(c['routes'].get(str(r),0) for r in range(1,6)) for c in L],'| log and route disagree on',sum(c['tip'] for c in L),'balls')
c=json.load(open(P+'check-joined.json')); print('the 1,000 check games (734\'s): touched a game %.1f, glanced or backward %.1f, half innings a game %.1f, fouls a game %.1f'%(sum(c['routes'].values())/1000,(c['routes']['1']+c['routes']['2'])/1000,c['half']/1000,c['r']['F']/1000))
