# 7b2r5b, the build sheet's patch: part B (hits) of the runner's clock, whole, on a copy of js/ as it is after 7b2r5k (hits84, 85 and 86 in one, the word `unsure` gone). BALL.clock.hits null: off.   python3 -I build87.py COPY
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); p=sys.argv[1]+'/js/core/ball.js'; s=open(p).read()
def pairs(f): t=open(H+'/'+f).read(); i=t.index('\nA=['); j=t.index('\n]\n',i); d={}; exec(t[i:j+3],d); return d['A']
L=pairs('hits84.py')+pairs('hits85.py')+[
("    // Two out and one base ahead he is sure; else less so, and he takes care at third.\n    const sdOf = (rn, nb) => (H.unsure && (g.outs < 2 || nb - rn.from === 3) ? H.unsure : CK.sure);\n    const askOf = (rn, nb) => clockAsk(nb, g.outs, sdOf(rn, nb)) + (nb === 3 && g.outs < 2 ? H.care : 0);\n",
 "    // What a runner asks on a hit. Under two out: more for third, and more for home from second.\n    const askOf = (rn, nb) => clockAsk(nb, g.outs, CK.sure) + (g.outs > 1 ? 0 : nb === 3 ? H.care : nb === 4 && rn.from === 2 ? H.dear : 0);\n"),
("clockErr(rn.run, sdOf(rn, nb))","clockErr(rn.run, CK.sure)"),
("      if (H) { // the batter: sure at second and home, unsure and careful at third, with any outs\n        const sd = nb === 3 && H.unsure ? H.unsure : CK.sure;\n","      if (H) { // the batter: careful at third, with any outs\n"),
("clockErr(bt.run, sd)) > clockAsk(nb, g.outs, sd)","clockErr(bt.run, CK.sure)) > clockAsk(nb, g.outs, CK.sure)"),
]
for a,b in L: assert s.count(a)==1,(s.count(a),a[:90]); s=s.replace(a,b)
open(p,'w').write(s)
