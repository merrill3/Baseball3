#!/bin/bash
# R2.3k4: one line a probe (runs, BB%, K%, HR, H3 matched share, zone %, chase %). usage: show.sh [OUTDIR]
H=$(cd "$(dirname "$0")" && pwd); cd ${1:-$H/out/runs}
for f in *.season.json; do b=${f%.season.json}; node -e '
const l=require("./'$f'").line; let k={}; try{k=require("./'$b'.k4.json")}catch(e){}
const m=k.groups?k.groups.formH3:{}; const p=k.plate||{};
console.log("'$b'".padEnd(18), "runs",l["league.runs"].toFixed(3),"bb",l["league.bb_pct"].toFixed(2),"k",l["league.k_pct"].toFixed(2),"hr",l["league.hr"].toFixed(3),"| matched",m.matched!==undefined?(m.matched*100).toFixed(2):"-","zone",p.zone_pct,"chase",p.chase_pct)'; done
