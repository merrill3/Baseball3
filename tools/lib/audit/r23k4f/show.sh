#!/bin/bash
# R2.3k4f: one line per engine.js run file: spread ratio by group (k4e's spread.js), zone % by group, matched, gap, between, chase.
H=$(cd "$(dirname "$0")" && pwd)
for f0 in "$@"; do [ -s "$f0" ] || { echo "$f0: not yet"; continue; }; f=$(realpath "$f0")
node "$H/../r23k4e/spread.js" "$f" | node -e '
let s="";process.stdin.on("data",d=>s+=d).on("end",()=>{const d=JSON.parse(s),E=require(process.argv[1]),p=E.scatter.pairs;
console.log(require("path").basename(process.argv[1]).padEnd(12),"spread",Object.keys(d.spread).map(g=>d.spread[g].ratio.toFixed(3)).join(" "),
"| zone EA",E.countGroups["even-ahead"].zone_pct.toFixed(2),"B",E.countGroups.behind.zone_pct.toFixed(2),"lg",E.plate.zone_pct.toFixed(2),
"| match",(100*E.groups.formH3.matched).toFixed(2),"gap",p.pooled.gx.toFixed(2),p.pooled.gz.toFixed(2),"betw",p.between.gx.toFixed(2),p.between.gz.toFixed(2),"chase",E.plate.chase_pct.toFixed(2))})' "$f"
done
