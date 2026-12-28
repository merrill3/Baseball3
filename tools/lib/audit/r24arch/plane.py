# Which plane are a pitch file's plate_x and plate_z on?  python3 -I plane.py FILE.tsv.gz [more files]
# Savant's CSV notes say: through 2025 the front of the plate, from 2026 on its middle (state.md 572b). A file fetched at one time
# needn't agree with one fetched at another, so check before 2026 is set beside 2024-25 by height or side.
# It works the ball back from the plate to its release with the file's own speeds and pulls, at three planes, and prints how far each
# is from plate_x and plate_z (inches, median). The plane that reads 0 is the file's.
import sys
import numpy as np, pandas as pd
need = ['plate_x', 'plate_z', 'vx0', 'vy0', 'vz0', 'ax', 'ay', 'az', 'release_pos_x', 'release_pos_z', 'release_extension', 'release_pos_y']
for f in sys.argv[1:]:
    d = pd.read_csv(f, sep=None, engine='python', usecols=lambda c: c in need).dropna()
    yrel = d.release_pos_y if 'release_pos_y' in d.columns else 60.5 - d.release_extension
    a, b = .5 * d.ay, d.vy0
    t_at = lambda y: (-b - np.sqrt(b * b - 4 * a * (50 - y))) / (2 * a)   # seconds from y = 50 ft (before it: negative)
    tr = t_at(yrel)
    z50 = d.release_pos_z - d.vz0 * tr - .5 * d.az * tr * tr
    x50 = d.release_pos_x - d.vx0 * tr - .5 * d.ax * tr * tr
    out = []
    for name, y in (('front', 17 / 12), ('middle', 8.5 / 12), ('back', 0)):
        t = t_at(y)
        rz = (d.plate_z - (z50 + d.vz0 * t + .5 * d.az * t * t)) * 12
        rx = (d.plate_x - (x50 + d.vx0 * t + .5 * d.ax * t * t)) * 12
        out.append('%s: height %+.2f, side %+.2f' % (name, rz.median(), rx.median()))
    print(f.split('/')[-1], len(d), '|', ' | '.join(out))
