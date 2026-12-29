#!/bin/sh
# 7b2u3: Savant's public running-game tables, one request at a time, into $1 (outside the repository; they hold names). A file already there is kept.   sh fetch661.sh /root/w/sv
#   run-BASE-YEAR-MOVED.csv (runners), run-BASE-YEAR-All-L/R (by the pitcher's hand), pit-.. (pitchers), cat-BASE-YEAR (catchers)
D=$1; mkdir -p $D; S=https://baseballsavant.mlb.com/leaderboard
get() { [ -s $D/$1.csv ] && return; c=$(curl -sL -m 90 -A "Mozilla/5.0" -o $D/$1.t -w '%{http_code}' "$2&csv=true"); [ "$c" = 200 ] && head -c 200 $D/$1.t | grep -q player && mv $D/$1.t $D/$1.csv || echo "REFUSED OR EMPTY $1 $c"; sleep .4; }
for y in 2024 2025 2026; do for b in 2B 3B; do Q="game_type=Regular&n=1&prior_pk=All&season_end=$y&season_start=$y&split=yes&target_base=$b"
for m in All Hold Advance Out; do get run-$b-$y-$m "$S/basestealing-run-value?$Q&pitch_hand=all&runner_moved=$m"; get pit-$b-$y-$m "$S/pitcher-running-game?$Q&pitch_hand=all&runner_moved=$m"; done
for h in L R; do get run-$b-$y-All-$h "$S/basestealing-run-value?$Q&pitch_hand=$h&runner_moved=All"; done   # (Hold by hand is refused, 404)
get pit-$b-$y-All-L "$S/pitcher-running-game?$Q&pitch_hand=L&runner_moved=All"
get cat-$b-$y "$S/catcher-throwing?game_type=Regular&n=1&season_end=$y&season_start=$y&split=yes&target_base=$b"
done; done; ls $D/*.csv | wc -l
