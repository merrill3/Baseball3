#!/bin/sh
# MLB's seasons read as ours (state.md 501), from the repo's root, about two minutes.   SCR=SCRATCH sh mlb.sh     SCR/all holds pitches-20*.tsv.gz of releases audit-cache-v3 and -v2; writes SCR/mlb and SCR/val/MYYYY.json
A=tools/lib/audit; R=$A/r24-rule2; mkdir -p $SCR/mlb $SCR/val; [ -d $SCR/all2 ] || python3 $R/ruler.py $SCR/all $SCR/all2
[ -s $SCR/m.npz ] || { mkdir -p $SCR/c/x; ln -sf $SCR/all2/pitches-* $SCR/c/x/; sed 's/202\[45\]/202?/' $A/r24-04b9b/read.py > $SCR/read_all.py; python3 $A/r24-04b8/reader/mine.py $SCR/c $SCR/mine.npz & python3 $A/r24-04b12/read12.py $SCR/all2 $SCR/s12.npz; wait; python3 $SCR/read_all.py $SCR/all2 $SCR/m.npz >/dev/null; }
Y='2021 0
2022 0
2023 0
2024 0-10
2025 0-10
2026 0-10'; Y=${YEARS:-$Y}
echo "$Y" | xargs -P 2 -L1 python3 $R/mlbseason.py $SCR/all2 $SCR/mlb > /dev/null & echo "$Y" | xargs -P 2 -L1 python3 $R/sjmlb.py $SCR/mlb; wait
N=$(echo "$Y" | cut -d' ' -f1); F=$(for y in $N; do ls $SCR/mlb/M$y-*.rec; done)
echo "$F" | sed 's/.rec$//' | xargs -P 4 -n 4 node --max-old-space-size=3500 $R/row.js
echo "$F" | PYTHONWARNINGS=ignore xargs -P 4 -I{} sh -c "python3 $A/r24-04b8/sum8.py {} $SCR/mlb && python3 $A/r24-04b8/trial2/sumw.py {} $SCR/mlb && python3 $A/r24-04b9/sum9.py {} $SCR/mlb"
for y in $N; do S=$(ls $SCR/mlb/M$y-*.rec | sed 's/.*-//;s/.rec//' | sort -n | paste -sd,); echo $SCR/mlb M$y $S $SCR/val/M$y.json; done | xargs -P 4 -L1 python3 $R/read2.py
