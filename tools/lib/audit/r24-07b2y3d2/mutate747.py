# 7b2y3d2 (747): the reviewers' mutations (../r24-q744/null/mutate.py), put to the new code where its words changed, against afteranerror.test.js. Works on copies in /root/w/mut.   python3 mutate747.py > out/mutate747.txt
import subprocess,shutil,os,re
from concurrent.futures import ThreadPoolExecutor
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.abspath(H+'/../../../..'); t=open(H+'/../r24-q744/null/mutate.py').read(); a=t.index('M=['); ns={}; exec(t[a:t.index('\n]\n',a)+3],ns); old={m[0]:m for m in ns['M']}
B,G='js/core/ball.js','js/core/game.js'; O='(off.runners[0] ? 1 : 0) + (off.runners[1] ? 2 : 0) + (off.runners[2] ? 4 : 0)'
gone=['forced always false','forced always true','forced never cleared','two out never seen','batter-past row swapped','no push','runner share off by one base','steal: always the catcher','steal: lever p ignored (uses stealThrow)']
M=[m for n,m in old.items() if n not in gone]+[
 ('two out never seen',B,'W[g.outs === 2 ? 1 : 0]','W[0]'),('who is on: first ignored',B,O,O.replace('? 1 : 0)','? 0 : 0)',1)),('who is on: first and second swapped',B,O,'(off.runners[0] ? 2 : 0) + (off.runners[1] ? 1 : 0) + (off.runners[2] ? 4 : 0)'),
 ('always the first ending',B,'while (k < list.length - 1 && u >= s) s += list[++k][0];',''),('ends off by one place',B,'list[k].slice(2)','list[k].slice(1, 4)'),('infield and outfield drop swapped with the misplay left',B,"? 'dropOut' : 'dropIn']","? 'dropOut' : 'dropOut']"),
 ('steal: always the catcher',G,'pos = who[pick(who.map((p) => by[p]))]',"pos = (pick(who.map((p) => by[p])), 'C')"),('steal: lever p ignored (uses stealThrow)',G,'st = SE ? SE.p[lead.from === 1 ? 2 : g.bases[2] ? 1 : 0] : B3.tune.ERR.stealThrow','st = B3.tune.ERR.stealThrow'),
 ('steal: third taken not seen in the chance',G,'g.bases[2] ? 1 : 0] : B3','0] : B3'),('steal: of third reads second\'s chance',G,'lead.from === 1 ? 2 : g.bases[2]','g.bases[2]'),('steal: who by the base swapped',G,'W.who[k - 1]','W.who[2 - k]')]
def one(x):
    i,(name,f,a,b)=x; C='/root/w/mut/%d'%i; shutil.rmtree(C,ignore_errors=True); os.makedirs(C+'/tools'); shutil.copytree(R+'/js',C+'/js'); shutil.copytree(R+'/tools/tests',C+'/tools/tests'); shutil.copy(R+'/index.html',C); shutil.copytree(R+'/tools/lib',C+'/tools/lib',ignore=shutil.ignore_patterns('audit')); [shutil.copy(R+'/tools/'+g,C+'/tools') for g in os.listdir(R+'/tools') if g.endswith('.js')]
    if a:
        s=open(C+'/'+f).read()
        if s.count(a)!=1: return '?? %s: pattern found %d times'%(name,s.count(a))
        open(C+'/'+f,'w').write(s.replace(a,b))
    r=subprocess.run(['node','tools/test.js','afteranerror'],cwd=C,capture_output=True,text=True); shutil.rmtree(C); return '%-58s %s'%(name,'CAUGHT' if r.returncode else 'not caught')
if __name__=='__main__':
    with ThreadPoolExecutor(4) as p: print('\n'.join(p.map(one,enumerate(M))))
