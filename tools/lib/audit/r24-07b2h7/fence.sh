#!/bin/sh
# 7b2h7: lets a scratch copy move every park's fence: FENCE='[[-45,-2],[0,1],[45,-3]]' (feet added by direction, left line to right line; straight between).   sh fence.sh COPY   (after ../r24-07b2r5/copy75.sh COPY)
python3 -I - $1/tools/lib/audit/r24-07b2r2/rec50.js <<'P'
import sys; p=sys.argv[1]; s=open(p).read(); a="module.exports = function (B3) {\n"; assert s.count(a)==1
s=s.replace(a,a+"""  if (process.env.FENCE && !B3.fenced) { B3.fenced = 1; const F = JSON.parse(process.env.FENCE), add = (x) => { let i = 1; while (i < F.length - 1 && x > F[i][0]) i++; const u = F[i - 1], v = F[i]; return u[1] + (v[1] - u[1]) * (x - u[0]) / (v[0] - u[0]); };
    for (const t of B3.teams.list) { const q = t.park, k = {}; q.fence.concat(F.map((f) => [f[0], 0])).forEach((f) => { k[f[0]] = B3.data.fenceAt(f[0], q); }); q.fence = Object.keys(k).map(Number).sort((x, y) => x - y).map((x) => [x, k[x] + add(x)]); } }
"""); open(p,'w').write(s)
P
