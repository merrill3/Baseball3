# Outside answer 11's first check, on Savant's own infield plays (the architect's copies, outside the repository):
# third basemen's outs of 100 and Savant's own estimated success (made from its unbinned places and clocks), by side, speed and feet.
# python3 -I esr3.py DIR_WITH_YEAR-TEAM.json [role=5]
import json, glob, sys, random
from collections import defaultdict
d = sys.argv[1]; role = int(sys.argv[2]) if len(sys.argv) > 2 else 5
rows = []
for f in sorted(glob.glob(d + '/*.json')):
    for p in json.load(open(f)):
        if p.get('intercept_fielder_role_pos') != role or p.get('h_launch_speed') is None or p.get('adj_estimated_success_rate') is None: continue
        side = {'Lateral-3B': 'line', 'Lateral-1B': 'hole', 'In': 'in', 'Back': 'back'}.get(p.get('intercept_direction_group'), '?')
        rows.append((int(p['year']), float(p['h_launch_speed']), side, float(p['intercept_point_distance_for_fielder'] or 0), 1 if str(p.get('is_hit_into_play_field_out')) == '1' else 0,
                     float(p['adj_estimated_success_rate']), p.get('resp_bat_side'), p.get('fielder_role_display_name'), p.get('target_mlb_id')))
print(len(rows), 'plays; sides', {s: sum(1 for r in rows if r[2] == s) for s in ('hole', 'line', 'in', 'back', '?')})
print('names', sorted({r[7] for r in rows})[:8])
def cell(sel):
    n = len(sel)
    if n < 40: return '      .        '
    out = 100 * sum(r[4] for r in sel) / n; est = 100 * sum(r[5] for r in sel) / n
    by = defaultdict(list)
    for r in sel: by[r[8]].append(r[4] - r[5])
    ids = list(by); random.seed(7); ds = []
    for _ in range(200):
        s = [x for i in random.choices(ids, k=len(ids)) for x in by[i]]; ds.append(100 * sum(s) / len(s))
    ds.sort()
    return '%3.0f/%3.0f %+5.1f (%.1f) %4d' % (out, est, out - est, (ds[168] - ds[31]) / 2, n)
for yrs, nm in (((2024, 2025), '2024-25'), ((2026,), '2026')):
    for lo, hi in ((85, 98), (98, 130)):
        for bs in ('RL', 'R', 'L'):
            print('\n%s, %d to %d mph, batters %s: outs of 100 / Savant\'s estimate, the difference (error by fielders), plays' % (nm, lo, hi, bs))
            print('  feet for the fielder:     0-5                      5-10                     10-15                    15-20                    20-30                    all')
            for side in ('hole', 'line', 'in', 'back'):
                sel = [r for r in rows if r[0] in yrs and lo <= r[1] < hi and r[2] == side and r[6] in bs]
                print('  %-5s' % side, ' | '.join(cell([r for r in sel if a <= r[3] < b]) for a, b in ((0, 5), (5, 10), (10, 15), (15, 20), (20, 30), (0, 999))))
