# Basics: sizes, the drift, the weighting of JUDGED, my slopes beside the packet's printed ones.
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from vlib import *; import vlib
print('shapes: p757', vlib._P.shape, '| draws', {k: v.shape for k, v in BOOT.items()})
b = BASE
print('rows whose error the years set (years SD/root3 > judged sampling), by group:', *('%s %d' % (g, ((SD3 / np.sqrt(3)) > b.sJ)[i].sum()) for g, i in zip(GS, b.gi)))
print('rows with drift 0 after taking sampling out, by group:', *('%s %d of %d' % (g, (TAU[i] == 0).sum(), len(i)) for g, i in zip(GS, b.gi)))
# is JUDGED's sampling variance what .25/.25/.5 of (half 2024, half 2025, all 2026) gives? a half year has twice a year's variance
pred = np.sqrt(.0625 * 2 * b.sy[0] ** 2 + .0625 * 2 * b.sy[1] ** 2 + .25 * b.sy[2] ** 2)
r = b.sJ / pred
print('JUDGED sampling SD over what .25/.25/.5 predicts: median %.3f, 10th %.3f, 90th %.3f' % tuple(np.percentile(r, [50, 10, 90])), '| by group median', *('%s %.3f' % (g, np.median(r[i])) for g, i in zip(GS, b.gi)))
# does JUDGED's value sit at .25/.25/.5 of the years, within the split's own noise?
d = PV['judged'] - (.25 * b.Y[0] + .25 * b.Y[1] + .5 * b.Y[2]); e = np.sqrt(.0625 * b.sy[0] ** 2 + .0625 * b.sy[1] ** 2)
print('JUDGED less .25/.25/.5 of the years, in its own errors: RMS %.2f, past two %d of %d, largest %.1f' % (np.sqrt(np.mean((d / e) ** 2)), (np.abs(d / e) > 2).sum(), NR, np.abs(d / e).max()))
for w3 in ((1 / 3, 1 / 3, 1 / 3), (.2, .2, .6), (.3, .3, .4)):
    d2 = PV['judged'] - (w3[0] * b.Y[0] + w3[1] * b.Y[1] + w3[2] * b.Y[2]); print('   same with weights', tuple(round(x, 3) for x in w3), ': RMS %.2f' % np.sqrt(np.mean((d2 / e) ** 2)))
print('my step weights (normal proxy):', ' '.join('%.3f' % x for x in WT))
print('my slopes a mph on JUDGED (packet printed +.989 -.981 -.569 -.757 +.733 +.938 +.990 +.838):', ' '.join('%+.3f' % slope(PV['judged'], i) for _, i in LINES))
print('my slopes a mph on INPUT  (packet printed +.906 -.975 -.562 -.734 +.727 +.989 +1.006 +.863):', ' '.join('%+.3f' % slope(PV['input'], i) for _, i in LINES))
print('my slopes a mph on ALL (used for the wrong models):', ' '.join('%+.3f' % slope(PV['all'], i) for _, i in LINES), '| unweighted:', ' '.join('%+.3f' % slope(PV['all'], i, np.ones(9) / 9) for _, i in LINES))
# the drift's ties in the packet's world: correlation between two rows' drift = the cosine between their year vectors
c = UNIT.T @ UNIT; iu = np.triu_indices(NR, 1); ok = (TAU[iu[0]] > 0) & (TAU[iu[1]] > 0)
print('ties of the drift in the packet\'s world (one mix of three year vectors): mean |corr| over row pairs with drift %.2f (two free rows would give .64 by construction, truly untied rows 0); pairs past .9: %.0f of 100; past .5: %.0f of 100' % (np.abs(c[iu][ok]).mean(), 100 * (np.abs(c[iu][ok]) > .9).mean(), 100 * (np.abs(c[iu][ok]) > .5).mean()))
cs = np.corrcoef(BOOT['judged'].T)
print('ties of the sampling (JUDGED draws): mean |corr| %.3f; pairs past .5: %d of %d' % (np.abs(cs[iu]).mean(), (np.abs(cs[iu]) > .5).sum(), len(iu[0])))
# family table
print('\nfamily | rows | years SD: smallest, largest | drift (sampling out): smallest, largest, rows at 0 | pooled drift | judged sampling SD: smallest, largest | mean of years var over sampling var (1 = no drift)')
for n, i in FAM:
    t = TAU[i]; print('%-24s %2d | %.3f %.3f | %.3f %.3f, %d | %.3f | %.3f %.3f | %.2f' % (n, len(i), SD3[i].min(), SD3[i].max(), t.min(), t.max(), (t == 0).sum(), TAUP[i][0], b.sJ[i].min(), b.sJ[i].max(), np.mean(SD3[i] ** 2 / b.svar[i])))
