# 7b2y3c (736): 645's recorder copy, plus the engine's own chance of the catch (cp) in the note on a ball in the air, and what the missed catch reads. Draws nothing.   python3 build736.py REPO COPY
import sys,os,subprocess; H=os.path.dirname(os.path.abspath(__file__)); R,C=sys.argv[1:3]
subprocess.check_call([sys.executable,H+'/../r24-07b2y/build645.py',R,C]); p=C+'/js/core/ball.js'; t=open(p).read()
a="{ k: 'a', pos: fd.pos,"; assert t.count(a)==1
t=t.replace(a,"{ cp: (best.margin >= 0.35 ? 1 : logistic((best.margin - B.catchAt) / B.catchSd)) * (OUTF[fd.pos] ? 1 - unsure(best, path) : 1), k: 'a', pos: fd.pos,"); open(p,'w').write(t)
