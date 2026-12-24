# What the build prints beside its judge, from the judge seasons' pitch files: hit batters by side and type, the platoon edge with and without them, chases by type at like places, strikeouts looking by type.
#   python3 print.py BIG_DIR [SEEDS=233-256] [REC_DIR]     REC_DIR: a few of the same seasons played with reader/rec.js (it knows each pitcher's Command): hit batters by Command
# MLB's numbers are the second reader's (reader/out/hit.txt, split.txt, bytype.txt; 482b). "At like places": what MLB's hitters would chase at this same engine's places, as worked out there on seeds 122 and 257.
import sys, os, json, glob, numpy as np
H = os.path.dirname(os.path.abspath(__file__)) + '/..'; P = sys.argv[1]; a, b = (sys.argv[2] if len(sys.argv) > 2 else '233-256').split('-'); SEEDS = range(int(a), int(b) + 1); T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS']
DT = np.dtype([('px', '<f4'), ('z', '<f4'), ('pid', '<u4'), ('bid', '<u4'), ('t', 'u1'), ('b', 'u1'), ('s', 'u1'), ('sl', 'u1'), ('tl', 'u1'), ('f', 'u1'), ('cs', 'u1'), ('x', 'u1')])
W = json.load(open(H + '/../rule/mlb-card.json'))['woba']; O = {}
for arm in ('jhead', 'jbuild'):
    R = []
    for s in SEEDS:
        d = np.fromfile(f'{P}/{arm}-{s}.pit', DT); f = d['f']; pa, hb, k, sw, wh = [(f & i) > 0 for i in (8, 64, 32, 1, 2)]; same = d['sl'] == d['tl']; off = (f & 128) == 0; two = d['s'] == 2; look = k & (d['cs'] == 1); r = {}
        for n, m in (('same', same), ('other', ~same), ('all', same | ~same)): r['hbp ' + n] = 100 * (hb & m).sum() / (pa & m).sum()
        c = json.load(open(f'{H}/out/seasons/{arm}-{s}.json'))['types']; w = {}
        for n, q in (('same', 'all|same'), ('other', 'all|opp')): h = r['hbp ' + n] / 100; w[n] = c[q]['woba']; w[n + ' without'] = c[q]['woba'] - h * W['hit_by_pitch']  # as the reader's: a hit batter counts as nothing
        r['edge'] = 1000 * (w['other'] - w['same']); r['edge without'] = 1000 * (w['other without'] - w['same without'])
        for i, t in enumerate(T):
            m = d['t'] == i; r['chase ' + t] = 100 * (m & off & sw).sum() / (m & off).sum(); r['look ' + t] = 1000 * (m & look).sum() / two.sum()
            for n, q in (('same', same), ('other', ~same)): r[f'hb {t} {n}'] = 1000 * (m & q & hb).sum() / (m & q).sum()
        r['looking'] = 100 * look.sum() / k.sum(); m = (d['t'] != 1) & two; r['look SI'], r['look others'] = r['look SI'], 1000 * (m & look).sum() / two.sum(); R.append(r)
    O[arm] = {k: np.array([r[k] for r in R]) for k in R[0]}
def line(n, k, mlb, d=2):
    h, x = O['jhead'][k], O['jbuild'][k]; e = (x - h).std(ddof=1) / len(h) ** .5; print(f'{n:44s} {h.mean():8.{d}f} {x.mean():8.{d}f}   {(x - h).mean():+.{d}f} ± {e:.{d}f}   MLB {mlb}')
print(f'{len(list(SEEDS))} seasons a side: head, build, build less head (± one standard error)'); line('hit batters %, same side', 'hbp same', '1.33'); line('hit batters %, other side', 'hbp other', '0.94'); line('hit batters %, all', 'hbp all', '1.12')
line('platoon edge, wOBA x 1000 (card weights)', 'edge', '16.4', 1); line('the same without hit batters', 'edge without', '19.1', 1); line('strikeouts looking %', 'looking', '23.1 to 23.7'); line('of 1,000 two-strike pitches, looking on sinkers', 'look SI', '10.6', 1); line('the same, every other type', 'look others', '34.3', 1)
HB = dict(FF='3.3 / 1.7', SI='7.3 / 1.3', FC='1.1 / 3.5', SL='1.1 / 4.8', ST='1.8 / 8.6', CU='2.8 / 3.9', CH='5.3 / 0.3', FS='5.8 / 0.6')
for t in T: print(f'  hit batters a 1,000 {t}, same / other: head ' + ' / '.join('%.1f' % O['jhead'][f'hb {t} {n}'].mean() for n in ('same', 'other')) + '   build ' + ' / '.join('%.1f' % O['jbuild'][f'hb {t} {n}'].mean() for n in ('same', 'other')) + '   MLB ' + HB[t])
RAW = dict(FF=23.8, SI=24.7, FC=27.1, SL=32.5, ST=30.8, CU=30.3, CH=33.9, FS=36.1); AT = dict(FF=24.0, SI=23.7, FC=26.9, SL=33.9, ST=31.5, CU=30.4, CH=33.3, FS=34.9)
print('\nchase %: head, build, MLB; and MLB\'s hitters at the build\'s places, the build less that')
for t in T: h, x = (O[k]['chase ' + t].mean() for k in ('jhead', 'jbuild')); print(f'  {t}  {h:.1f}  {x:.1f}  {RAW[t]}   {AT[t]}  {x - AT[t]:+.1f}')
if len(sys.argv) > 3:
    RT = np.dtype([('px', '<f4'), ('z', '<f4'), ('ev', '<f4'), ('la', '<f4'), ('sd', '<f4'), ('jl', '<f4'), ('pid', '<u4'), ('bid', '<u4'), ('gm', '<u2'), ('t', 'u1'), ('b', 'u1'), ('s', 'u1'), ('sl', 'u1'), ('tl', 'u1'), ('sp', 'u1'), ('f', 'u1'), ('cs', 'u1'), ('evt', 'u1'), ('inn', 'u1')])
    print('\nhit batters %, by the pitcher\'s Command, thirds of pitches (sharp, middle, wild); MLB\'s slope on walks is half of ours')
    for arm in ('jhead', 'jbuild'):
        F = sorted(glob.glob(f'{sys.argv[3]}/{arm}-*.rec')); d = np.concatenate([np.fromfile(f, RT) for f in F]); q = np.searchsorted(np.quantile(d['sd'], [1 / 3, 2 / 3]), d['sd']); f = d['f']; print(f'  {arm:7s} {len(F)} seasons  ' + ' / '.join('%.2f' % (100 * ((f & 64) > 0)[q == j].sum() / ((f & 8) > 0)[q == j].sum()) for j in range(3)))
