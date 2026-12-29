#!/bin/sh
# 7b2u5: three more public tables, one request at a time, into $1 (outside the repository; they hold names): Savant's pop times by catcher (pop-YEAR), its pitchers' page (cust-YEAR), and extension (ext-YEAR). Heights: the league's people page is refused here (the network settings), so there are none.   sh fetch663.sh /root/w/x       (after 7b2u3's fetch661.sh /root/w/sv)
D=$1; mkdir -p $D; S=https://baseballsavant.mlb.com/leaderboard
get() { [ -s $D/$1 ] && return; c=$(curl -sL -m 90 -A "Mozilla/5.0" -o $D/$1.t -w '%{http_code}' "$2"); [ "$c" = 200 ] && mv $D/$1.t $D/$1 || echo "REFUSED $1 $c"; sleep .5; }
for y in 2024 2025 2026; do get pop-$y.csv "$S/poptime?year=$y&team=&min2b=0&min3b=0&csv=true"
get cust-$y.csv "$S/custom?year=$y&type=pitcher&filter=&min=1&selections=pa,single,walk,hit_by_pitch,strikeout,k_percent,bb_percent,fastball_avg_speed,n_fastball_formatted,release_extension,pitch_hand,player_age,p_formatted_ip,p_game,p_starting_p,p_pickoff_attempt_1b,p_foul,pitch_count&chart=false&x=pa&y=pa&r=no&chartType=beeswarm&csv=true"; done
# extension, release height and arm angle by pitcher (Savant's search, grouped by pitcher)
for y in 2024 2025 2026; do get ext-$y.csv "https://baseballsavant.mlb.com/statcast_search/csv?all=true&hfGT=R%7C&hfSea=$y%7C&player_type=pitcher&group_by=name&min_pitches=0&min_results=0&min_pas=0&sort_col=pitches&sort_order=desc&chk_stats_release_extension=on"; done
