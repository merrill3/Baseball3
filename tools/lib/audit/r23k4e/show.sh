#!/bin/bash
# R2.3k4e: one line per engine.js run file: link r, spread ratio by group, zone % by group, matched, gap, between (seed 1 reads).
H=$(cd "$(dirname "$0")" && pwd)
for f in "$@"; do [ -s "$f" ] || { echo "$f: not yet"; continue; }
node -e '
const f=process.argv[1], E=require(f), S=require(process.argv[2]+"/spread.js");
' "$f" "$H" 2>/dev/null
node "$H/spread.js" "$f" | node -e '
let s="";process.stdin.on("data",d=>s+=d).on("end",()=>{const d=JSON.parse(s),E=require(process.argv[1]),p=E.scatter.pairs;
const r=(x)=>x==null?"-":(+x).toFixed(3);
console.log(require("path").basename(process.argv[1]).padEnd(22),"link",r(d.link.x),r(d.link.z),"| spread",Object.keys(d.spread).map(g=>g+" "+d.spread[g].ratio.toFixed(3)).join(" "),
"| zone EA",E.countGroups["even-ahead"].zone_pct.toFixed(2),"B",E.countGroups.behind.zone_pct.toFixed(2),"lg",E.plate.zone_pct.toFixed(2),
"| matched",(100*E.groups.formH3.matched).toFixed(2),"gap",p.pooled.gx,p.pooled.gz,"betw",p.between.gx,p.between.gz,"chase",E.plate.chase_pct.toFixed(2))})' "$f"
done
