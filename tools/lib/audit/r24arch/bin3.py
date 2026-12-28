# How far the 15 ft cells of Savant's infield plays sit from Savant's own distance for the fielder (1 ft steps, same file), third basemen,
# balls 85 mph up, by side. python3 -I bin3.py DIR [role=5]
import json, glob, sys, math
d = sys.argv[1]; role = int(sys.argv[2]) if len(sys.argv) > 2 else 5
R = []
for f in sorted(glob.glob(d + '/*.json')):
    for p in json.load(open(f)):
        if p.get('intercept_fielder_role_pos') != role or p.get('h_launch_speed') is None: continue
        if float(p['h_launch_speed']) < 85: continue
        g = {'Lateral-3B': 'line', 'Lateral-1B': 'hole', 'In': 'in', 'Back': 'back'}.get(p.get('intercept_direction_group'))
        try:
            sx, sy, px, py = (float(p[k]) for k in ('intercept_fielder_starting_position_x', 'intercept_fielder_starting_position_y', 'intercept_point_x', 'intercept_point_y'))
            ds = float(p['intercept_point_distance_for_fielder'])
        except (TypeError, ValueError): continue
        # feet aside as the cells give it: across the line from home to his start; plus is toward second (the hole, for a third baseman)
        r = math.hypot(sx, sy); ux, uy = sx / r, sy / r; ax, ay = px - sx, py - sy
        aside = ax * uy - ay * ux; along = ax * ux + ay * uy
        R.append((int(p['year']), g, ds, math.hypot(ax, ay), aside, along, 1 if str(p.get('is_hit_into_play_field_out')) == '1' else 0, sx, sy))
def pc(v, q): v = sorted(v); return v[min(len(v) - 1, int(q / 100 * len(v)))] if v else float('nan')
print(len(R), 'plays, 85 mph up')
print('\nThe cells\' distance less Savant\'s own, feet (5 25 50 75 95), by Savant\'s side:')
for g in ('hole', 'line', 'in', 'back'):
    v = [r[3] - r[2] for r in R if r[1] == g]
    print('  %-5s %5d  ' % (g, len(v)) + ' '.join('%+5.1f' % pc(v, q) for q in (5, 25, 50, 75, 95)))
print('\nIn each cell of feet aside from the cells (plus: toward the hole), Savant\'s own: its distance 10 50 90, its side of 100 (hole line in back), outs of 100')
for lo, hi in ((-27, -20), (-20, -15), (-15, -10), (-10, -5), (-5, 0), (0, 5), (5, 10), (10, 15), (15, 20), (20, 27)):
    for yrs, nm in (((2024, 2025), '24-25'), ((2026,), '2026')):
        s = [r for r in R if lo <= r[4] < hi and r[0] in yrs]
        if len(s) < 40: continue
        n = len(s); sh = [100 * sum(1 for r in s if r[1] == g) / n for g in ('hole', 'line', 'in', 'back')]
        print('  %+4d to %+4d %s %5d | %4.0f %4.0f %4.0f | %3.0f %3.0f %3.0f %3.0f | %3.0f' % (lo, hi, nm, n, pc([r[2] for r in s], 10), pc([r[2] for r in s], 50), pc([r[2] for r in s], 90), *sh, 100 * sum(r[6] for r in s) / n))
print('\nBy Savant\'s own side and distance: what the cells say of feet aside (10 50 90), and the share the cells put on the WRONG side')
for g, sg in (('hole', 1), ('line', -1)):
    for lo, hi in ((0, 5), (5, 10), (10, 15), (15, 20), (20, 30)):
        s = [r for r in R if r[1] == g and lo <= r[2] < hi]
        if len(s) < 40: continue
        v = [sg * r[4] for r in s]
        print('  %-5s %2d-%2d ft %5d | %+5.1f %+5.1f %+5.1f | wrong side %3.0f of 100' % (g, lo, hi, len(s), pc(v, 10), pc(v, 50), pc(v, 90), 100 * sum(1 for x in v if x < 0) / len(v)))
