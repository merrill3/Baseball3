import subprocess,shutil,os,re,sys
sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v751/code/my')
import mut
from concurrent.futures import ThreadPoolExecutor
B=mut.B
mut.MODE='full'
mut.M=[
 ('r26 lever on: outfield drop still draws the .35',B,'const bExtra = !L && outfield && g.rng.chance(0.35) ? 2 : 1;','const bExtra = outfield && g.rng.chance(0.35) && !L ? 2 : 1;'),
 ('r27 lostOutEnds draws twice',B,'const u = g.rng.next();\n    let k = 0, s = list[0][0];','const u = (g.rng.next(), g.rng.next());\n    let k = 0, s = list[0][0];'),
 ('r28 null: errorPlay .25 to .30',B,'g.rng.chance(0.25) ? 2 : 1','g.rng.chance(0.30) ? 2 : 1'),
 ('r29 null: outfield drop .35 to .5',B,'g.rng.chance(0.35) ? 2 : 1','g.rng.chance(0.5) ? 2 : 1'),
]
with ThreadPoolExecutor(3) as p:
    for line in p.map(mut.one,enumerate(mut.M)): print(line,flush=True)
