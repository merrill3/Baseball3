# readarm.sh ARM seeds.. : all reads side by side
S=/tmp/claude-0/s/712026395133/scratchpad; A=tools/lib/audit/r24arch; a=$1; shift; L=$(for s in $*; do echo $S/ec/$a-$s; done); C=$(echo $L|tr ' ' ,)
python3 -I tools/lib/audit/r24-04b25/doubleskind25.py $L > $S/dk-$a.txt & python3 -I tools/lib/audit/r24-04b25/deepflies25.py $L > $S/df-$a.txt & python3 -I tools/lib/audit/r24-04b24/totals24.py $a=$C > $S/tt-$a.txt & wait
cat $S/dk-$a.txt $S/df-$a.txt $S/tt-$a.txt
