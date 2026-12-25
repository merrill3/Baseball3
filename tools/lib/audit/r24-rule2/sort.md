# The old rule's 499 lines, sorted

MLB is the mean of 2024 to 2026 read by our reader (a gap line: 0). Written by `mkrule2.py`.

| Old line | Was | Now | Read as | MLB | Trades against | Later step, or why |
|---|---|---|---|---|---|---|
| j misses | gate | gate |  | 0 | all misses | misses by height and type |
| j fouls | gate | guard |  | 0 | misses, balls in play |  |
| j side fouled | gate | guard |  | 0 | misses, balls in play |  |
| j FF bottom in | gate | gate |  | 9.7567 | four-seamers' launch, misses up | four-seamers at the bottom |
| j high in | gate | drop |  |  |  | the two gates of misses up say it |
| j high off | gate | drop |  |  |  | the two gates of misses up say it |
| j rise top, errors | gate | drop |  |  |  | counts errors, so it grows with the seasons played; read in points instead |
| j rise bottom, errors | gate | drop |  |  |  | counts errors, so it grows with the seasons played; read in points instead |
| j strikeouts | gate | drop |  |  |  | strikeouts again |
| j exit gap | gate | drop |  |  |  | exit speed by type says it |
| j order | gate | drop |  |  |  | exit speed by type says it |
| j FF on top | gate | drop |  |  |  | exit speed by type says it |
| j FF over CH | gate | drop |  |  |  | exit speed by type says it |
| j best FF launch | gate | drop |  |  |  | j best launch FF says it |
| j value mean | gate | drop |  |  |  | its parts are gates |
| j value FF | guard | gate |  | -0.0088 | use, hangers, homers by type | run value by type, worst |
| j value SI | guard | gate |  | 0.0047 | use, hangers, homers by type | run value by type, worst |
| j value FC | guard | gate |  | -0.0081 | use, hangers, homers by type | run value by type, worst |
| j value SL | guard | gate |  | -0.0066 | use, hangers, homers by type | run value by type, worst |
| j value ST | guard | gate |  | 0.0056 | use, hangers, homers by type | run value by type, worst |
| j value CU | guard | gate |  | -0.0009 | use, hangers, homers by type | run value by type, worst |
| j value CH | guard | gate |  | 0.0339 | use, hangers, homers by type | run value by type, worst |
| j value FS | guard | gate |  | -0.0051 | use, hangers, homers by type | run value by type, worst |
| j 110+ | guard | guard |  | 1.4608 | homers, misses up and down |  |
| j launch FF | guard | guard |  | 20.2589 | homers, hits by kind of ball |  |
| j launch SI | guard | guard |  | 5.1525 | homers, hits by kind of ball |  |
| j launch FC | guard | guard |  | 16.3527 | homers, hits by kind of ball |  |
| j launch SL | guard | guard |  | 13.9705 | homers, hits by kind of ball |  |
| j launch ST | guard | guard |  | 19.0046 | homers, hits by kind of ball |  |
| j launch CU | guard | guard |  | 10.3647 | homers, hits by kind of ball |  |
| j launch CH | guard | guard |  | 8.8956 | homers, hits by kind of ball |  |
| j launch FS | guard | guard |  | 6.7075 | homers, hits by kind of ball |  |
| j exit FF | guard | guard |  | 2.3298 | homers, hits by kind of ball |  |
| j exit SI | guard | guard |  | 0.6895 | homers, hits by kind of ball |  |
| j exit FC | guard | guard |  | -0.6746 | homers, hits by kind of ball |  |
| j exit SL | guard | guard |  | -0.9838 | homers, hits by kind of ball |  |
| j exit ST | guard | guard |  | -2.6321 | homers, hits by kind of ball |  |
| j exit CU | guard | guard |  | -1.0336 | homers, hits by kind of ball |  |
| j exit CH | guard | guard |  | -2.7314 | homers, hits by kind of ball |  |
| j exit FS | guard | guard |  | -2.0617 | homers, hits by kind of ball |  |
| j homers FF | guard | guard |  | 5.3928 | homers, hits by kind of ball |  |
| j homers SI | guard | guard |  | 3.0575 | homers, hits by kind of ball |  |
| j homers FC | guard | guard |  | 4.9293 | homers, hits by kind of ball |  |
| j homers SL | guard | guard |  | 4.8293 | homers, hits by kind of ball |  |
| j homers ST | guard | guard |  | 4.7609 | homers, hits by kind of ball |  |
| j homers CU | guard | guard |  | 4.4802 | homers, hits by kind of ball |  |
| j homers CH | guard | guard |  | 3.5659 | homers, hits by kind of ball |  |
| j homers FS | guard | guard |  | 3.5075 | homers, hits by kind of ball |  |
| j homers mean gap | guard | drop |  |  |  | its eight types are read |
| j pop-ups FF | guard | guard |  | 13.8981 | homers, hits by kind of ball |  |
| j pop-ups SI | guard | guard |  | 5.5208 | homers, hits by kind of ball |  |
| j pop-ups FC | guard | guard |  | 11.6397 | homers, hits by kind of ball |  |
| j pop-ups SL | guard | guard |  | 10.0727 | homers, hits by kind of ball |  |
| j pop-ups ST | gate | guard |  | 13.1939 | homers, hits by kind of ball |  |
| j pop-ups CU | gate | guard |  | 6.5717 | homers, hits by kind of ball |  |
| j pop-ups CH | guard | guard |  | 7.9562 | homers, hits by kind of ball |  |
| j pop-ups FS | guard | guard |  | 6.5182 | homers, hits by kind of ball |  |
| j in play | read | drop |  |  |  | what misses and fouls leave |
| j rise top | read | guard |  | 1.7064 | homers, misses up and down |  |
| j rise bottom | read | guard |  | -1.6003 | homers, misses up and down |  |
| j slope inside FF | read | guard |  | -0.0725 | homers, misses up and down |  |
| j exit | read | guard |  | 89.5863 | homers, misses up and down |  |
| j launch | read | guard |  | 13.5911 | homers, misses up and down |  |
| j pop-ups | read | guard |  | 10.0595 | homers, misses up and down |  |
| j ground | read | guard |  | 43.3411 | homers, misses up and down |  |
| j value worst | read | drop |  |  |  | its parts are gates |
| j launch mean gap | read | drop |  |  |  | its eight types are read |
| j ground mean gap | read | drop |  |  |  | its eight types are read |
| j spread mean gap | read | drop |  |  |  | its eight types are read |
| j best launch mean gap | read | drop |  |  |  | its eight types are read |
| j spread FF | read | guard |  | 27.1844 | homers, hits by kind of ball |  |
| j spread SI | read | guard |  | 27.8903 | homers, hits by kind of ball |  |
| j spread FC | read | guard |  | 28.2853 | homers, hits by kind of ball |  |
| j spread SL | read | guard |  | 28.9167 | homers, hits by kind of ball |  |
| j spread ST | read | guard |  | 28.8438 | homers, hits by kind of ball |  |
| j spread CU | read | guard |  | 28.0235 | homers, hits by kind of ball |  |
| j spread CH | read | guard |  | 29.2871 | homers, hits by kind of ball |  |
| j spread FS | read | guard |  | 28.8784 | homers, hits by kind of ball |  |
| j best launch FF | read | guard |  | 13.5685 | homers, hits by kind of ball |  |
| j best launch SI | read | guard |  | 6.9022 | homers, hits by kind of ball |  |
| j best launch FC | read | guard |  | 13.399 | homers, hits by kind of ball |  |
| j best launch SL | read | guard |  | 13.5701 | homers, hits by kind of ball |  |
| j best launch ST | read | guard |  | 17.1506 | homers, hits by kind of ball |  |
| j best launch CU | read | guard |  | 14.2646 | homers, hits by kind of ball |  |
| j best launch CH | read | guard |  | 11.8221 | homers, hits by kind of ball |  |
| j best launch FS | read | guard |  | 10.3746 | homers, hits by kind of ball |  |
| j pop-ups mean gap | read | drop |  |  |  | its eight types are read |
| j worth | guard, today | recorded |  |  | levels | R2.5c (prices); the alarm of plan-review.md rings till then |
| 1 miss mean | gate | drop |  |  |  | a share of today's miss; read in points |
| 1 miss inside, just off | gate | guard | r 1 miss inside, just off, signed | 0.3307 | strikeouts, fouls |  |
| 1 miss inside, just in | gate | guard | r 1 miss inside, just in, signed | 0.1277 | strikeouts, fouls |  |
| 1 miss outside, just off | gate | guard | r 1 miss outside, just off, signed | 0.6931 | strikeouts, fouls |  |
| 1 miss outside, just in | gate | guard | r 1 miss outside, just in, signed | 0.3576 | strikeouts, fouls |  |
| 1 miss low, just off | gate | gate | r 1 miss low, just off, signed | 1.3473 | misses at the other end, four-seamers' launch, the uppercut | misses low, just off |
| 1 miss low, just in | gate | gate | r 1 miss low, just in, signed | 0.6744 | misses at the other end, four-seamers' launch, the uppercut | misses low, just in |
| 1 miss high, just off | gate | gate | r 1 miss high, just off, signed | 1.0572 | misses at the other end, four-seamers' launch, the uppercut | misses high, just off |
| 1 miss high, just in | gate | gate | r 1 miss high, just in, signed | 0.3047 | misses at the other end, four-seamers' launch, the uppercut | misses high, just in |
| 1 miss off two edges | gate | guard | r 1 miss off two edges, signed | 0.5964 | strikeouts, fouls |  |
| 1 miss just inside a corner | gate | guard | r 1 miss just inside a corner, signed | 1.0064 | strikeouts, fouls |  |
| 1 miss middle | gate | guard | r 1 miss middle, signed | 0.028 | strikeouts, fouls |  |
| 1 miss far inside | gate | guard | r 1 miss far inside, signed | -0.201 | strikeouts, fouls |  |
| 1 miss far outside | gate | guard | r 1 miss far outside, signed | 0.9764 | strikeouts, fouls |  |
| 1 miss far low | gate | guard | r 1 miss far low, signed | 0.5743 | strikeouts, fouls |  |
| 1 miss far high | gate | guard | r 1 miss far high, signed | 0.0791 | strikeouts, fouls |  |
| 2 foul mean | gate | drop |  |  |  | a share of today's miss; read in points |
| 2 foul FF in | gate | gate | r 2 foul FF in, signed | 0.2427 | balls in play, strikeouts | fouls by type, worst |
| 2 foul SI in | gate | gate | r 2 foul SI in, signed | 0.248 | balls in play, strikeouts | fouls by type, worst |
| 2 foul FC in | gate | gate | r 2 foul FC in, signed | 0.0754 | balls in play, strikeouts | fouls by type, worst |
| 2 foul SL in | gate | gate | r 2 foul SL in, signed | 0.2399 | balls in play, strikeouts | fouls by type, worst |
| 2 foul ST in | gate | gate | r 2 foul ST in, signed | 0.8159 | balls in play, strikeouts | fouls by type, worst |
| 2 foul CU in | gate | gate | r 2 foul CU in, signed | 0.6364 | balls in play, strikeouts | fouls by type, worst |
| 2 foul CH in | gate | gate | r 2 foul CH in, signed | 0.4493 | balls in play, strikeouts | fouls by type, worst |
| 2 foul FS in | gate | gate | r 2 foul FS in, signed | -0.3054 | balls in play, strikeouts | fouls by type, worst |
| 2 foul FF off | gate | gate | r 2 foul FF off, signed | 0.4798 | balls in play, strikeouts | fouls by type, worst |
| 2 foul SI off | gate | gate | r 2 foul SI off, signed | 0.4168 | balls in play, strikeouts | fouls by type, worst |
| 2 foul FC off | gate | gate | r 2 foul FC off, signed | 0.6568 | balls in play, strikeouts | fouls by type, worst |
| 2 foul SL off | gate | gate | r 2 foul SL off, signed | 0.6927 | balls in play, strikeouts | fouls by type, worst |
| 2 foul ST off | gate | gate | r 2 foul ST off, signed | 0.7508 | balls in play, strikeouts | fouls by type, worst |
| 2 foul CU off | gate | gate | r 2 foul CU off, signed | 0.3407 | balls in play, strikeouts | fouls by type, worst |
| 2 foul CH off | gate | gate | r 2 foul CH off, signed | 0.4407 | balls in play, strikeouts | fouls by type, worst |
| 2 foul FS off | gate | gate | r 2 foul FS off, signed | -0.0647 | balls in play, strikeouts | fouls by type, worst |
| 2 play mean | gate | drop |  |  |  | what misses and fouls leave |
| 2 play FF in | gate | drop |  |  |  | what misses and fouls leave |
| 2 play SI in | gate | drop |  |  |  | what misses and fouls leave |
| 2 play FC in | gate | drop |  |  |  | what misses and fouls leave |
| 2 play SL in | gate | drop |  |  |  | what misses and fouls leave |
| 2 play ST in | gate | drop |  |  |  | what misses and fouls leave |
| 2 play CU in | gate | drop |  |  |  | what misses and fouls leave |
| 2 play CH in | gate | drop |  |  |  | what misses and fouls leave |
| 2 play FS in | gate | drop |  |  |  | what misses and fouls leave |
| 2 play FF off | gate | drop |  |  |  | what misses and fouls leave |
| 2 play SI off | gate | drop |  |  |  | what misses and fouls leave |
| 2 play FC off | gate | drop |  |  |  | what misses and fouls leave |
| 2 play SL off | gate | drop |  |  |  | what misses and fouls leave |
| 2 play ST off | gate | drop |  |  |  | what misses and fouls leave |
| 2 play CU off | gate | drop |  |  |  | what misses and fouls leave |
| 2 play CH off | gate | drop |  |  |  | what misses and fouls leave |
| 2 play FS off | gate | drop |  |  |  | what misses and fouls leave |
| 3 foul mean | gate | drop |  |  |  | a share of today's miss; read in points |
| 3 foul 0 | gate | guard | r 3 foul 0, signed | 0.5824 | strikeouts, walks |  |
| 3 foul 1 | gate | guard | r 3 foul 1, signed | 0.2803 | strikeouts, walks |  |
| 3 foul 2 | gate | guard | r 3 foul 2, signed | 0.1929 | strikeouts, walks |  |
| 3 play mean | gate | drop |  |  |  | what misses and fouls leave |
| 3 play 0 | gate | drop |  |  |  | what misses and fouls leave |
| 3 play 1 | gate | drop |  |  |  | what misses and fouls leave |
| 3 play 2 | gate | drop |  |  |  | what misses and fouls leave |
| 1 off SI | guard | drop |  |  |  | read by type or by place already |
| 1 off FC | guard | drop |  |  |  | read by type or by place already |
| m mean | gate | drop |  |  |  | a share of today's miss; read in points |
| m 0 | gate | guard | r m 0, signed | 0.2524 | strikeouts, walks |  |
| m 1 | gate | guard | r m 1, signed | 0.2805 | strikeouts, walks |  |
| m 2 | gate | guard | r m 2, signed | 0.125 | strikeouts, walks |  |
| t1 mean | gate | drop |  |  |  | a share of today's miss; read in points |
| t2 mean | gate | drop |  |  |  | a share of today's miss; read in points |
| t3 mean | gate | drop |  |  |  | a share of today's miss; read in points |
| t3 sinkers | gate | drop |  |  |  | read by type or by place already |
| t1 FF | guard | gate | r t1 FF, signed | -0.5427 | walks, zone % | chases by type, worst |
| t1 SI | guard | gate | r t1 SI, signed | -0.2181 | walks, zone % | chases by type, worst |
| t1 FC | guard | gate | r t1 FC, signed | -0.411 | walks, zone % | chases by type, worst |
| t1 SL | guard | gate | r t1 SL, signed | -0.6298 | walks, zone % | chases by type, worst |
| t1 ST | guard | gate | r t1 ST, signed | -0.6759 | walks, zone % | chases by type, worst |
| t1 CU | guard | gate | r t1 CU, signed | -0.575 | walks, zone % | chases by type, worst |
| t1 CH | guard | gate | r t1 CH, signed | -0.5363 | walks, zone % | chases by type, worst |
| t1 FS | guard | gate | r t1 FS, signed | -0.4872 | walks, zone % | chases by type, worst |
| t2 FF | guard | gate | r t2 FF, signed | -0.2069 | called strikes, strikeouts | swings in the zone by type, worst |
| t2 SI | guard | gate | r t2 SI, signed | -0.7159 | called strikes, strikeouts | swings in the zone by type, worst |
| t2 FC | guard | gate | r t2 FC, signed | -0.7805 | called strikes, strikeouts | swings in the zone by type, worst |
| t2 SL | guard | gate | r t2 SL, signed | -0.8156 | called strikes, strikeouts | swings in the zone by type, worst |
| t2 ST | guard | gate | r t2 ST, signed | -0.7573 | called strikes, strikeouts | swings in the zone by type, worst |
| t2 CU | guard | gate | r t2 CU, signed | -0.7306 | called strikes, strikeouts | swings in the zone by type, worst |
| t2 CH | guard | gate | r t2 CH, signed | -0.7325 | called strikes, strikeouts | swings in the zone by type, worst |
| t2 FS | guard | gate | r t2 FS, signed | -0.5561 | called strikes, strikeouts | swings in the zone by type, worst |
| t3 FF | guard | guard | r t3 FF, signed | -0.7395 | strikeouts, walks |  |
| t3 SI | guard | guard | r t3 SI, signed | -0.7541 | strikeouts, walks |  |
| t3 FC | guard | guard | r t3 FC, signed | -0.7628 | strikeouts, walks |  |
| t3 SL | guard | guard | r t3 SL, signed | -0.713 | strikeouts, walks |  |
| t3 ST | guard | guard | r t3 ST, signed | -0.9083 | strikeouts, walks |  |
| t3 CU | guard | guard | r t3 CU, signed | -0.2823 | strikeouts, walks |  |
| t3 CH | guard | guard | r t3 CH, signed | -0.7227 | strikeouts, walks |  |
| t3 FS | guard | guard | r t3 FS, signed | -0.8189 | strikeouts, walks |  |
| k looking | gate | recorded |  | 5.2712 | strikeouts, the umpire | 4b11, inside 4c (called third strikes off the outside edge) |
| k swinging | gate | drop |  |  |  | strikeouts less those looking |
| k together | gate | drop |  |  |  | strikeouts again |
| 1 | gate | guard |  | -0.0115 | walks, strikeouts |  |
| 2 | gate | guard |  | 0.3678 | walks, strikeouts |  |
| 3 | gate | guard |  | -3.7443 | walks, strikeouts |  |
| 4 | gate | guard |  | -0.849 | walks, strikeouts |  |
| 5 | gate | guard |  | -0.4403 | walks, strikeouts |  |
| 6 | gate | guard |  | -1.3262 | walks, strikeouts |  |
| 3 mean | gate | drop |  |  |  | its twelve counts are read |
| 4 mean | gate | drop |  |  |  | its twelve counts are read |
| 5 mean | gate | drop |  |  |  | its twelve counts are read |
| 3 0-0 | guard | guard | s 3 0-0 | -0.2966 | walks, strikeouts |  |
| 4 in 0-0 | guard | guard | s 4 in 0-0 | -0.7823 | walks, strikeouts |  |
| 4 off 0-0 | guard | guard | s 4 off 0-0 | -0.3218 | walks, strikeouts |  |
| 5 0-0 | guard | guard |  | 55.3871 | walks, swings |  |
| 3 0-1 | guard | guard | s 3 0-1 | -0.1783 | walks, strikeouts |  |
| 4 in 0-1 | guard | guard | s 4 in 0-1 | -0.9551 | walks, strikeouts |  |
| 4 off 0-1 | guard | guard | s 4 off 0-1 | -0.3813 | walks, strikeouts |  |
| 5 0-1 | guard | guard |  | 46.481 | walks, swings |  |
| 3 0-2 | guard | guard | s 3 0-2 | 0.0137 | walks, strikeouts |  |
| 4 in 0-2 | guard | guard | s 4 in 0-2 | -0.8604 | walks, strikeouts |  |
| 4 off 0-2 | guard | guard | s 4 off 0-2 | -0.4264 | walks, strikeouts |  |
| 5 0-2 | guard | guard |  | 33.4033 | walks, swings |  |
| 3 1-0 | guard | guard | s 3 1-0 | -0.3801 | walks, strikeouts |  |
| 4 in 1-0 | guard | guard | s 4 in 1-0 | -1.1185 | walks, strikeouts |  |
| 4 off 1-0 | guard | guard | s 4 off 1-0 | -0.4507 | walks, strikeouts |  |
| 5 1-0 | guard | guard |  | 56.7267 | walks, swings |  |
| 3 1-1 | guard | guard | s 3 1-1 | -0.2957 | walks, strikeouts |  |
| 4 in 1-1 | guard | guard | s 4 in 1-1 | -0.8297 | walks, strikeouts |  |
| 4 off 1-1 | guard | guard | s 4 off 1-1 | -0.4378 | walks, strikeouts |  |
| 5 1-1 | guard | guard |  | 51.4711 | walks, swings |  |
| 3 1-2 | guard | guard | s 3 1-2 | -0.1193 | walks, strikeouts |  |
| 4 in 1-2 | guard | guard | s 4 in 1-2 | -0.6608 | walks, strikeouts |  |
| 4 off 1-2 | guard | guard | s 4 off 1-2 | -0.7364 | walks, strikeouts |  |
| 5 1-2 | guard | guard |  | 38.9849 | walks, swings |  |
| 3 2-0 | guard | guard | s 3 2-0 | -1.0219 | walks, strikeouts |  |
| 4 in 2-0 | guard | guard | s 4 in 2-0 | -1.887 | walks, strikeouts |  |
| 4 off 2-0 | guard | guard | s 4 off 2-0 | -0.953 | walks, strikeouts |  |
| 5 2-0 | guard | guard |  | 60.5935 | walks, swings |  |
| 3 2-1 | guard | guard | s 3 2-1 | -0.4516 | walks, strikeouts |  |
| 4 in 2-1 | guard | guard | s 4 in 2-1 | -1.1472 | walks, strikeouts |  |
| 4 off 2-1 | guard | guard | s 4 off 2-1 | -0.974 | walks, strikeouts |  |
| 5 2-1 | guard | guard |  | 57.9701 | walks, swings |  |
| 3 2-2 | guard | guard | s 3 2-2 | -0.1449 | walks, strikeouts |  |
| 4 in 2-2 | guard | guard | s 4 in 2-2 | -0.5746 | walks, strikeouts |  |
| 4 off 2-2 | guard | guard | s 4 off 2-2 | -0.9077 | walks, strikeouts |  |
| 5 2-2 | guard | guard |  | 47.9695 | walks, swings |  |
| 3 3-0 | guard | guard | s 3 3-0 | -0.2323 | walks, strikeouts |  |
| 4 in 3-0 | guard | guard | s 4 in 3-0 | -1.0386 | walks, strikeouts |  |
| 4 off 3-0 | guard | guard | s 4 off 3-0 | -0.3528 | walks, strikeouts |  |
| 5 3-0 | guard | guard |  | 64.3736 | walks, swings |  |
| 3 3-1 | guard | guard | s 3 3-1 | -0.7536 | walks, strikeouts |  |
| 4 in 3-1 | guard | guard | s 4 in 3-1 | -1.953 | walks, strikeouts |  |
| 4 off 3-1 | guard | guard | s 4 off 3-1 | -1.4994 | walks, strikeouts |  |
| 5 3-1 | guard | guard |  | 63.062 | walks, swings |  |
| 3 3-2 | guard | guard | s 3 3-2 | -0.5955 | walks, strikeouts |  |
| 4 in 3-2 | guard | guard | s 4 in 3-2 | -0.6252 | walks, strikeouts |  |
| 4 off 3-2 | guard | guard | s 4 off 3-2 | -1.1454 | walks, strikeouts |  |
| 5 3-2 | guard | guard |  | 59.8348 | walks, swings |  |
| 6 place | gate | guard |  | 0 | zone %, walks |  |
| 6 height | gate | guard |  | 0 | zone %, walks |  |
| 6 chase+waste | gate | guard |  | 0 | zone %, walks |  |
| 6 behind FF | guard | guard |  | 63.5869 | walks, swings |  |
| 6 behind SI | guard | guard |  | 62.5394 | walks, swings |  |
| 6 behind FC | guard | guard |  | 60.9114 | walks, swings |  |
| 6 behind SL | guard | guard |  | 55.5082 | walks, swings |  |
| 6 behind ST | guard | guard |  | 54.5104 | walks, swings |  |
| 6 behind CU | guard | guard |  | 52.1791 | walks, swings |  |
| 6 behind CH | guard | guard |  | 48.877 | walks, swings |  |
| 6 behind FS | guard | guard |  | 47.2907 | walks, swings |  |
| 6 ground FF | guard | guard |  | 33.9389 | homers, hits by kind of ball |  |
| 6 ground SI | guard | guard |  | 56.4382 | homers, hits by kind of ball |  |
| 6 ground FC | guard | guard |  | 39.9453 | homers, hits by kind of ball |  |
| 6 ground SL | guard | guard |  | 42.9232 | homers, hits by kind of ball |  |
| 6 ground ST | guard | guard |  | 35.1958 | homers, hits by kind of ball |  |
| 6 ground CU | guard | guard |  | 47.3731 | homers, hits by kind of ball |  |
| 6 ground CH | guard | guard |  | 50.4996 | homers, hits by kind of ball |  |
| 6 ground FS | guard | guard |  | 53.9751 | homers, hits by kind of ball |  |
| 6 ground mean | guard | drop |  |  |  | its eight types are read |
| 6 ground mean six | guard | drop |  |  |  | its eight types are read |
| 6 cells place | guard | guard |  | 0 | zone %, walks |  |
| 6 cells height | guard | guard |  | 0 | zone %, walks |  |
| g4 1 table | guard | guard |  | 0 | zone %, walks |  |
| g4 2 CH same | guard | guard |  | 4.3806 | platoon edge, misses by type |  |
| g4 2 CH opp | guard | guard |  | 15.4401 | platoon edge, misses by type |  |
| g4 2 SI same | guard | guard |  | 21.7883 | platoon edge, misses by type |  |
| g4 2 SI opp | guard | guard |  | 11.5409 | platoon edge, misses by type |  |
| g4 2 ST same | guard | guard |  | 11.2944 | platoon edge, misses by type |  |
| g4 2 ST opp | guard | guard |  | 5.1935 | platoon edge, misses by type |  |
| g4 3 best, two | guard | guard |  | 1.1426 | platoon edge, misses by type |  |
| g4 3 best, before | guard | guard |  | 0.9391 | platoon edge, misses by type |  |
| g4 4 runners | guard | guard |  | -4.3936 | platoon edge, misses by type |  |
| g4 5 second time | guard | guard |  | -6.1735 | platoon edge, misses by type |  |
| g4 5 third time | guard | guard |  | -7.2401 | platoon edge, misses by type |  |
| g runs | guard | gate | n runs | 4.4446 | everything; walks and homers most | runs |
| g HR | guard | gate |  | 1.1442 | flies' carry, 110+ mph, launch | homers |
| g K% | guard | gate |  | 22.3643 | misses a swing, fouls with two strikes, walks | strikeouts |
| g BB% | guard | gate |  | 8.3119 | aim, chase, strikeouts | walks |
| g HBP% | read | recorded |  | 1.1196 | aim | 4b10 (inside pitches) |
| g whiff | guard, today | gate |  | 25.3573 | strikeouts, fouls | misses |
| g BABIP | guard, today | gate | n babip | 0.2902 | hits by kind of ball, doubles | BABIP |
| g whiff FF | guard | guard |  | 21.8937 | strikeouts |  |
| g whiff SI | guard | guard |  | 13.7102 | strikeouts |  |
| g whiff FC | guard | guard |  | 22.9667 | strikeouts |  |
| g whiff SL | guard | guard |  | 33.5459 | strikeouts |  |
| g whiff ST | guard | guard |  | 31.504 | strikeouts |  |
| g whiff CU | guard | guard |  | 31.7041 | strikeouts |  |
| g whiff CH | guard | guard |  | 31.1362 | strikeouts |  |
| g whiff FS | guard | guard |  | 34.5164 | strikeouts |  |
| g SP whiff FF | guard | guard |  | 20.9568 | strikeouts |  |
| g SP whiff SI | guard | guard |  | 12.7242 | strikeouts |  |
| g SP whiff FC | guard | guard |  | 22.0523 | strikeouts |  |
| g SP whiff SL | guard | guard |  | 32.1399 | strikeouts |  |
| g SP whiff ST | guard | guard |  | 31.0509 | strikeouts |  |
| g SP whiff CU | guard | guard |  | 31.6152 | strikeouts |  |
| g SP whiff CH | guard | guard |  | 30.6687 | strikeouts |  |
| g SP whiff FS | guard | guard |  | 33.0413 | strikeouts |  |
| g RP whiff FF | guard | guard |  | 23.2404 | strikeouts |  |
| g RP whiff SI | guard | guard |  | 14.8794 | strikeouts |  |
| g RP whiff FC | guard | guard |  | 24.305 | strikeouts |  |
| g RP whiff SL | guard | guard |  | 34.9855 | strikeouts |  |
| g RP whiff ST | guard | guard |  | 31.9717 | strikeouts |  |
| g RP whiff CU | guard | guard |  | 31.9322 | strikeouts |  |
| g RP whiff CH | guard | guard |  | 32.028 | strikeouts |  |
| g RP whiff FS | guard | guard |  | 36.7968 | strikeouts |  |
| g use SP FF | guard | guard |  | 32.0967 | platoon edge, misses by type |  |
| g use SP SI | guard | guard |  | 14.9439 | platoon edge, misses by type |  |
| g use SP FC | guard | guard |  | 8.0412 | platoon edge, misses by type |  |
| g use SP SL | guard | guard |  | 12.2054 | platoon edge, misses by type |  |
| g use SP ST | guard | guard |  | 6.7864 | platoon edge, misses by type |  |
| g use SP CU | guard | guard |  | 10.527 | platoon edge, misses by type |  |
| g use SP CH | guard | guard |  | 12.0229 | platoon edge, misses by type |  |
| g use SP FS | guard | guard |  | 3.3764 | platoon edge, misses by type |  |
| g use RP FF | guard | guard |  | 30.865 | platoon edge, misses by type |  |
| g use RP SI | guard | guard |  | 17.4624 | platoon edge, misses by type |  |
| g use RP FC | guard | guard |  | 7.695 | platoon edge, misses by type |  |
| g use RP SL | guard | guard |  | 16.718 | platoon edge, misses by type |  |
| g use RP ST | guard | guard |  | 9.3246 | platoon edge, misses by type |  |
| g use RP CU | guard | guard |  | 6.1396 | platoon edge, misses by type |  |
| g use RP CH | guard | guard |  | 8.6622 | platoon edge, misses by type |  |
| g use RP FS | guard | guard |  | 3.1334 | platoon edge, misses by type |  |
| g SP #1 | guard | guard |  | 38.8437 | platoon edge, misses by type |  |
| g SP #2 | guard | guard |  | 25.2817 | platoon edge, misses by type |  |
| g SP #3 | guard | guard |  | 17.0154 | platoon edge, misses by type |  |
| g RP #1 | guard | guard |  | 45.9197 | platoon edge, misses by type |  |
| g RP #2 | guard | guard |  | 29.4461 | platoon edge, misses by type |  |
| g RP #3 | guard | guard |  | 15.1375 | platoon edge, misses by type |  |
| g K% spread | guard | recorded |  | 4.6589 | misses, aim | steps 11 and 12 (the players) |
| g SP innings | guard | guard |  | 5.1503 | walks, strikeouts |  |
| g RP busiest | guard, today | recorded |  | 108.0667 | starters' innings | the bullpen pass (roster turnover, state.md 5011) |
| r K% SP | read | guard |  | 21.9515 | walks, strikeouts |  |
| r K% RP | read | guard |  | 23.292 | walks, strikeouts |  |
| g first pitch | guard | guard |  | 61.7627 | walks, strikeouts |  |
| g walk spread | guard | recorded |  | 1.9728 | misses, aim | steps 11 and 12 (the players) |
| g worth | guard | recorded |  |  | levels | R2.5c (prices); the alarm of plan-review.md rings till then |
| g ladders | guard | script |  |  |  | no MLB number: against the engine of today |
| g time | guard | script |  |  |  | no MLB number: against the engine of today |
| g save | guard | script |  |  |  | no MLB number: against the engine of today |
| g tests | guard | script |  |  |  | no MLB number: against the engine of today |
| g gametest | guard | script |  |  |  | no MLB number: against the engine of today |
| g seasontest | guard | script |  |  |  | no MLB number: against the engine of today |
| g boot-check | guard | script |  |  |  | no MLB number: against the engine of today |
| r chase | read | guard |  | 28.0412 | walks, strikeouts |  |
| r zone swing | read | guard |  | 66.5179 | walks, strikeouts |  |
| r called | read | guard |  | 31.2228 | walks, strikeouts |  |
| g wild | guard | recorded |  |  | aim | 4b10 (inside pitches) |
| g first swings | guard | guard |  | 31.6475 | walks, strikeouts |  |
| 7a | read | drop |  |  |  | read by type or by place already |
| 7b | read | drop |  |  |  | read by type or by place already |
| r looking | read | drop |  |  |  | strikeouts less those looking |
| r off two | read | recorded |  | 21.0081 | aim | 4b10 (inside pitches) |
| v FF | read | drop |  |  |  | run value by type again, against another middle |
| v SI | read | drop |  |  |  | run value by type again, against another middle |
| v FC | read | drop |  |  |  | run value by type again, against another middle |
| v SL | read | drop |  |  |  | run value by type again, against another middle |
| v ST | read | drop |  |  |  | run value by type again, against another middle |
| v CU | read | drop |  |  |  | run value by type again, against another middle |
| v CH | read | drop |  |  |  | run value by type again, against another middle |
| v FS | read | drop |  |  |  | run value by type again, against another middle |
| s chase | guard | recorded |  | 5.6237 | misses, aim | steps 11 and 12 (the players) |
| s K | guard | recorded |  | 5.6463 | misses, aim | steps 11 and 12 (the players) |
| w Discipline | guard, today | recorded |  |  | levels | R2.5c (prices); the alarm of plan-review.md rings till then |
| r t1 mean, points | read | drop |  |  |  | its parts are read |
| r t1 FF, signed | read | gate |  | -0.5427 | walks, zone % | chases by type, worst |
| r t1 SI, signed | read | gate |  | -0.2181 | walks, zone % | chases by type, worst |
| r t1 FC, signed | read | gate |  | -0.411 | walks, zone % | chases by type, worst |
| r t1 SL, signed | read | gate |  | -0.6298 | walks, zone % | chases by type, worst |
| r t1 ST, signed | read | gate |  | -0.6759 | walks, zone % | chases by type, worst |
| r t1 CU, signed | read | gate |  | -0.575 | walks, zone % | chases by type, worst |
| r t1 CH, signed | read | gate |  | -0.5363 | walks, zone % | chases by type, worst |
| r t1 FS, signed | read | gate |  | -0.4872 | walks, zone % | chases by type, worst |
| r t2 mean, points | read | drop |  |  |  | its parts are read |
| r t2 FF, signed | read | gate |  | -0.2069 | called strikes, strikeouts | swings in the zone by type, worst |
| r t2 SI, signed | read | gate |  | -0.7159 | called strikes, strikeouts | swings in the zone by type, worst |
| r t2 FC, signed | read | gate |  | -0.7805 | called strikes, strikeouts | swings in the zone by type, worst |
| r t2 SL, signed | read | gate |  | -0.8156 | called strikes, strikeouts | swings in the zone by type, worst |
| r t2 ST, signed | read | gate |  | -0.7573 | called strikes, strikeouts | swings in the zone by type, worst |
| r t2 CU, signed | read | gate |  | -0.7306 | called strikes, strikeouts | swings in the zone by type, worst |
| r t2 CH, signed | read | gate |  | -0.7325 | called strikes, strikeouts | swings in the zone by type, worst |
| r t2 FS, signed | read | gate |  | -0.5561 | called strikes, strikeouts | swings in the zone by type, worst |
| r t3 mean, points | read | drop |  |  |  | its parts are read |
| r t3 FF, signed | read | drop |  |  | strikeouts, walks | the same number as t3 FF |
| r t3 SI, signed | read | drop |  |  | strikeouts, walks | the same number as t3 SI |
| r t3 FC, signed | read | drop |  |  | strikeouts, walks | the same number as t3 FC |
| r t3 SL, signed | read | drop |  |  | strikeouts, walks | the same number as t3 SL |
| r t3 ST, signed | read | drop |  |  | strikeouts, walks | the same number as t3 ST |
| r t3 CU, signed | read | drop |  |  | strikeouts, walks | the same number as t3 CU |
| r t3 CH, signed | read | drop |  |  | strikeouts, walks | the same number as t3 CH |
| r t3 FS, signed | read | drop |  |  | strikeouts, walks | the same number as t3 FS |
| r in two FF | read | guard |  | 0.1084 | strikeouts, walks |  |
| r in two SI | read | guard |  | -0.5957 | strikeouts, walks |  |
| r in two FC | read | guard |  | -0.7296 | strikeouts, walks |  |
| r in two SL | read | guard |  | -0.1897 | strikeouts, walks |  |
| r in two ST | read | guard |  | -0.3829 | strikeouts, walks |  |
| r in two CU | read | guard |  | -0.317 | strikeouts, walks |  |
| r in two CH | read | guard |  | -0.1898 | strikeouts, walks |  |
| r in two FS | read | guard |  | -0.1096 | strikeouts, walks |  |
| r Discipline | read | recorded |  |  | levels | R2.5c (prices); the alarm of plan-review.md rings till then |
| r Command | read | recorded |  |  | levels | R2.5c (prices); the alarm of plan-review.md rings till then |
| r m mean, points | read | drop |  |  |  | its parts are read |
| r m 0, signed | read | drop |  |  | strikeouts, walks | the same number as m 0 |
| r m 1, signed | read | drop |  |  | strikeouts, walks | the same number as m 1 |
| r m 2, signed | read | drop |  |  | strikeouts, walks | the same number as m 2 |
| r m 0-2, signed | read | guard |  | 0.0374 | strikeouts, walks |  |
| r m 1-2, signed | read | guard |  | 0.1564 | strikeouts, walks |  |
| r m 2-2, signed | read | guard |  | 0.2607 | strikeouts, walks |  |
| r m 3-2, signed | read | guard |  | -0.0456 | strikeouts, walks |  |
| r 1 miss mean, points | read | drop |  |  |  | its parts are read |
| r 1 miss inside, just off, signed | read | drop |  |  | strikeouts, walks | the same number as 1 miss inside, just off |
| r 1 miss inside, just in, signed | read | drop |  |  | strikeouts, walks | the same number as 1 miss inside, just in |
| r 1 miss outside, just off, signed | read | drop |  |  | strikeouts, walks | the same number as 1 miss outside, just off |
| r 1 miss outside, just in, signed | read | drop |  |  | strikeouts, walks | the same number as 1 miss outside, just in |
| r 1 miss low, just off, signed | read | gate |  | 1.3473 | misses at the other end, four-seamers' launch, the uppercut | misses low, just off |
| r 1 miss low, just in, signed | read | gate |  | 0.6744 | misses at the other end, four-seamers' launch, the uppercut | misses low, just in |
| r 1 miss high, just off, signed | read | gate |  | 1.0572 | misses at the other end, four-seamers' launch, the uppercut | misses high, just off |
| r 1 miss high, just in, signed | read | gate |  | 0.3047 | misses at the other end, four-seamers' launch, the uppercut | misses high, just in |
| r 1 miss off two edges, signed | read | drop |  |  | strikeouts, walks | the same number as 1 miss off two edges |
| r 1 miss just inside a corner, signed | read | drop |  |  | strikeouts, walks | the same number as 1 miss just inside a corner |
| r 1 miss middle, signed | read | drop |  |  | strikeouts, walks | the same number as 1 miss middle |
| r 1 miss far inside, signed | read | drop |  |  | strikeouts, walks | the same number as 1 miss far inside |
| r 1 miss far outside, signed | read | drop |  |  | strikeouts, walks | the same number as 1 miss far outside |
| r 1 miss far low, signed | read | drop |  |  | strikeouts, walks | the same number as 1 miss far low |
| r 1 miss far high, signed | read | drop |  |  | strikeouts, walks | the same number as 1 miss far high |
| r 2 foul mean, points | read | drop |  |  |  | its parts are read |
| r 2 foul FF in, signed | read | gate |  | 0.2427 | balls in play, strikeouts | fouls by type, worst |
| r 2 foul SI in, signed | read | gate |  | 0.248 | balls in play, strikeouts | fouls by type, worst |
| r 2 foul FC in, signed | read | gate |  | 0.0754 | balls in play, strikeouts | fouls by type, worst |
| r 2 foul SL in, signed | read | gate |  | 0.2399 | balls in play, strikeouts | fouls by type, worst |
| r 2 foul ST in, signed | read | gate |  | 0.8159 | balls in play, strikeouts | fouls by type, worst |
| r 2 foul CU in, signed | read | gate |  | 0.6364 | balls in play, strikeouts | fouls by type, worst |
| r 2 foul CH in, signed | read | gate |  | 0.4493 | balls in play, strikeouts | fouls by type, worst |
| r 2 foul FS in, signed | read | gate |  | -0.3054 | balls in play, strikeouts | fouls by type, worst |
| r 2 foul FF off, signed | read | gate |  | 0.4798 | balls in play, strikeouts | fouls by type, worst |
| r 2 foul SI off, signed | read | gate |  | 0.4168 | balls in play, strikeouts | fouls by type, worst |
| r 2 foul FC off, signed | read | gate |  | 0.6568 | balls in play, strikeouts | fouls by type, worst |
| r 2 foul SL off, signed | read | gate |  | 0.6927 | balls in play, strikeouts | fouls by type, worst |
| r 2 foul ST off, signed | read | gate |  | 0.7508 | balls in play, strikeouts | fouls by type, worst |
| r 2 foul CU off, signed | read | gate |  | 0.3407 | balls in play, strikeouts | fouls by type, worst |
| r 2 foul CH off, signed | read | gate |  | 0.4407 | balls in play, strikeouts | fouls by type, worst |
| r 2 foul FS off, signed | read | gate |  | -0.0647 | balls in play, strikeouts | fouls by type, worst |
| r 2 play mean, points | read | drop |  |  |  | what misses and fouls leave |
| r 2 play FF in, signed | read | drop |  |  |  | what misses and fouls leave |
| r 2 play SI in, signed | read | drop |  |  |  | what misses and fouls leave |
| r 2 play FC in, signed | read | drop |  |  |  | what misses and fouls leave |
| r 2 play SL in, signed | read | drop |  |  |  | what misses and fouls leave |
| r 2 play ST in, signed | read | drop |  |  |  | what misses and fouls leave |
| r 2 play CU in, signed | read | drop |  |  |  | what misses and fouls leave |
| r 2 play CH in, signed | read | drop |  |  |  | what misses and fouls leave |
| r 2 play FS in, signed | read | drop |  |  |  | what misses and fouls leave |
| r 2 play FF off, signed | read | drop |  |  |  | what misses and fouls leave |
| r 2 play SI off, signed | read | drop |  |  |  | what misses and fouls leave |
| r 2 play FC off, signed | read | drop |  |  |  | what misses and fouls leave |
| r 2 play SL off, signed | read | drop |  |  |  | what misses and fouls leave |
| r 2 play ST off, signed | read | drop |  |  |  | what misses and fouls leave |
| r 2 play CU off, signed | read | drop |  |  |  | what misses and fouls leave |
| r 2 play CH off, signed | read | drop |  |  |  | what misses and fouls leave |
| r 2 play FS off, signed | read | drop |  |  |  | what misses and fouls leave |
| r 3 foul mean, points | read | drop |  |  |  | its parts are read |
| r 3 foul 0, signed | read | drop |  |  | strikeouts, walks | the same number as 3 foul 0 |
| r 3 foul 1, signed | read | drop |  |  | strikeouts, walks | the same number as 3 foul 1 |
| r 3 foul 2, signed | read | drop |  |  | strikeouts, walks | the same number as 3 foul 2 |
| r 3 play mean, points | read | drop |  |  |  | what misses and fouls leave |
| r 3 play 0, signed | read | drop |  |  |  | what misses and fouls leave |
| r 3 play 1, signed | read | drop |  |  |  | what misses and fouls leave |
| r 3 play 2, signed | read | drop |  |  |  | what misses and fouls leave |
| r r9 foul mean, points | read | drop |  |  |  | its parts are read |
| r r9 foul inside, just off, signed | read | guard |  | 0.1777 | strikeouts, walks |  |
| r r9 foul inside, just in, signed | read | guard |  | 0.1017 | strikeouts, walks |  |
| r r9 foul outside, just off, signed | read | guard |  | 0.6629 | strikeouts, walks |  |
| r r9 foul outside, just in, signed | read | guard |  | 0.1651 | strikeouts, walks |  |
| r r9 foul low, just off, signed | read | guard |  | 0.0056 | strikeouts, walks |  |
| r r9 foul low, just in, signed | read | guard |  | 0.5406 | strikeouts, walks |  |
| r r9 foul high, just off, signed | read | guard |  | 0.9462 | strikeouts, walks |  |
| r r9 foul high, just in, signed | read | guard |  | 0.1415 | strikeouts, walks |  |
| r r9 foul off two edges, signed | read | guard |  | 0.6819 | strikeouts, walks |  |
| r r9 foul just inside a corner, signed | read | guard |  | 0.193 | strikeouts, walks |  |
| r r9 foul middle, signed | read | guard |  | 0.3439 | strikeouts, walks |  |
| r r9 foul far inside, signed | read | guard |  | 0.2534 | strikeouts, walks |  |
| r r9 foul far outside, signed | read | guard |  | 1.1313 | strikeouts, walks |  |
| r r9 foul far low, signed | read | guard |  | 0.876 | strikeouts, walks |  |
| r r9 foul far high, signed | read | guard |  | 0.0183 | strikeouts, walks |  |
| r r9 miss mean, points | read | drop |  |  |  | its parts are read |
| r r9 miss FF in, signed | read | gate |  | 0.1514 | strikeouts, whiffs by place | misses by type, worst |
| r r9 miss SI in, signed | read | gate |  | 0.151 | strikeouts, whiffs by place | misses by type, worst |
| r r9 miss FC in, signed | read | gate |  | 0.2467 | strikeouts, whiffs by place | misses by type, worst |
| r r9 miss SL in, signed | read | gate |  | 0.0688 | strikeouts, whiffs by place | misses by type, worst |
| r r9 miss ST in, signed | read | gate |  | 0.1025 | strikeouts, whiffs by place | misses by type, worst |
| r r9 miss CU in, signed | read | gate |  | 0.2024 | strikeouts, whiffs by place | misses by type, worst |
| r r9 miss CH in, signed | read | gate |  | 0.4257 | strikeouts, whiffs by place | misses by type, worst |
| r r9 miss FS in, signed | read | gate |  | 0.6068 | strikeouts, whiffs by place | misses by type, worst |
| r r9 miss FF off, signed | read | gate |  | 0.6458 | strikeouts, whiffs by place | misses by type, worst |
| r r9 miss SI off, signed | read | gate |  | 0.1292 | strikeouts, whiffs by place | misses by type, worst |
| r r9 miss FC off, signed | read | gate |  | 1.3115 | strikeouts, whiffs by place | misses by type, worst |
| r r9 miss SL off, signed | read | gate |  | 1.1012 | strikeouts, whiffs by place | misses by type, worst |
| r r9 miss ST off, signed | read | gate |  | 0.8491 | strikeouts, whiffs by place | misses by type, worst |
| r r9 miss CU off, signed | read | gate |  | 0.5247 | strikeouts, whiffs by place | misses by type, worst |
| r r9 miss CH off, signed | read | gate |  | 0.7275 | strikeouts, whiffs by place | misses by type, worst |
| r r9 miss FS off, signed | read | gate |  | 0.3374 | strikeouts, whiffs by place | misses by type, worst |
