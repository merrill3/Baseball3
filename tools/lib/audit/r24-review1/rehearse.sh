#!/bin/sh
# Item 8's rehearsal of the big test (rule 2.1): our seasons read by the code that reads MLB's (r24-rule2/mlb.sh, from pitch files), so nothing in js/ is touched.   sh rehearse.sh SEED OUT_DIR   from the repo's root
A=tools/lib/audit; R=$A/r24-rule2; s=$1; O=$2; D=${REV:-/root/b3-audit/rev}/$s; n=$(basename $s); export SCR=$O/w-$n PYTHONWARNINGS=ignore OMP_NUM_THREADS=1; [ -s $O/js-$n.sum.json ] && [ -s $O/js-$n.sj.json ] && exit 0; mkdir -p $SCR/mlb $O
sed 's/202\[45\]/20??/' $A/r24-04b9b/read.py > $SCR/read_all.py; python3 $SCR/read_all.py $D $SCR/m.npz >/dev/null && python3 $A/r24-04b12/read12.py $D $SCR/s12.npz >/dev/null || exit 1
python3 $R/mlbseason.py $D $SCR/mlb 2027 0 >/dev/null && sed "s/b = sub(b, ~b\['ip'\] | np.isfinite(b\['dep'\])) if y >= 2024 else b/b = b/; s#os.path.dirname(os.path.abspath(__file__))#'$PWD/$R'#" $R/sjmlb.py > $SCR/sj.py && python3 $SCR/sj.py $SCR/mlb 2027 0 || exit 1
node --max-old-space-size=3500 $R/row.js $SCR/mlb/M2027-0 && python3 $A/r24-04b8/sum8.py $SCR/mlb/M2027-0.rec $SCR/mlb && python3 $A/r24-04b8/trial2/sumw.py $SCR/mlb/M2027-0.rec $SCR/mlb && python3 $A/r24-04b9/sum9.py $SCR/mlb/M2027-0.rec $SCR/mlb || exit 1
for f in $SCR/mlb/M2027-0.*; do x=$(basename $f); case $x in *.rec|*.row) ;; *) mv $f $O/js-$n.${x#M2027-0.};; esac; done; rm -r $SCR; echo $n done
