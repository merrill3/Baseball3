You are helping me find out why left-handed MLB hitters meet a left-handed pitcher's pitches deeper (closer to the body) than right-handed hitters meet a right-handed pitcher's. I'm building a physics-based baseball simulator and want the real cause, not a fitted number for one group. I need your web search (bat-tracking research, vision and motor-control studies, hitting coaches, platoon and playing-time research) and your reasoning, not code. Everything below is measured unless it says "guess". Tell me if you think a number is misleading.

=== THE PUZZLE IN ONE LINE ===
Same hitter, same kind of pitch, same speed, side, height, count, rise, break and release point: a RIGHT-handed hitter meets a right-hander's pitches 1 to 2.4 inches FARTHER OUT IN FRONT than a left-hander's. A LEFT-handed hitter shows only about half an inch of that on fastballs, and on sinkers and breaking balls none, or the other way. The mirror image should be the same, and it isn't. The sinker is the clearest: about +2.1 inches for right-handed hitters, 0.0 for left-handed.

=== DATA ===
MLB Statcast with bat tracking, 2024 and 2025 (444,585 touched swings, bat speed 60 mph up) and 2026 beside (226,249). "Place" = inches in front of the hitter's body where bat meets ball. Every figure is OWN hand less OTHER hand, inside the same hitter, with those things held (each allowed its own worth near the fastball and on slow pitches). Plus = farther out in front (earlier). Five numbers are the 10th, 25th, 50th, 75th and 90th percentile. In brackets: error; number of own-hand balls. Contact only: a missed swing isn't in the tables.

A) By kind of pitch
2024 and 2025:
  four-seam  right +2.2 +2.2 +2.2 +2.2 +2.2 n 50715 | left +0.5 +0.7 +0.9 +1.2 +1.5 n 9862
  sinker     right +2.5 +2.3 +2.1 +1.7 +1.5 n 37985 | left +0.0 -0.1 +0.0 +0.2 +0.5 n 9605
  cutter     right +0.7 +1.3 +1.7 +1.8 +1.8 n 12228 | left -0.3 +0.7 +1.2 +1.7 +1.6 n 1829
  slider     right +0.8 +1.0 +1.1 +1.0 +1.0 n 44063 | left -0.6 -0.3 -0.1 +0.1 +0.2 n 8936
  curve      right +0.8 +0.8 +0.6 +0.4 +0.3 n 8197 | left -1.2 -1.2 -1.3 -0.9 -0.6 n 1738
  change     right +1.7 +1.5 +1.3 +1.3 +1.2 n 12256 | left -0.6 -0.3 -0.1 +0.1 +0.1 n 1110
2026:
  four-seam  right +2.0 +2.1 +2.1 +2.1 +2.2 n 20610 | left +0.5 +0.7 +1.2 +1.5 +1.7 n 5815
  sinker     right +3.1 +2.7 +2.4 +2.1 +1.8 n 18065 | left +0.4 +0.4 +0.4 +0.5 +0.5 n 6877
  cutter     right +0.9 +1.1 +1.6 +1.6 +1.4 n 5527 | left -0.0 +0.9 +1.1 +1.5 +1.9 n 1160
  slider     right +0.5 +0.6 +0.7 +0.8 +0.7 n 17689 | left -0.7 -0.4 -0.1 +0.2 +0.4 n 6189
  curve      right +1.2 +0.9 +1.0 +0.3 +0.6 n 3321 | left -1.6 -1.4 -1.0 -0.8 -0.4 n 909
  change     right +1.3 +1.5 +1.1 +1.2 +1.0 n 5074 | left +0.4 +0.2 +0.2 +0.5 +0.9 n 912

B) Pitches more than 3 mph under that pitcher's fastball, by slice
all                                LEFT -0.7 -0.4 -0.1 +0.1 +0.4 (0.07; 13488)         RIGHT +1.2 +1.4 +1.4 +1.5 +1.4 (0.04; 73417)        
     2026                          LEFT -0.6 -0.3 -0.1 +0.3 +0.5 (0.08; 8993)          RIGHT +1.0 +1.2 +1.2 +1.3 +1.3 (0.06; 30297)        
3 to 6 mph under                   LEFT +0.2 +0.7 +0.9 +0.9 +0.9 (0.15; 2229)          RIGHT +1.4 +1.8 +1.8 +2.1 +2.1 (0.09; 13923)        
     2026                          LEFT +0.4 +0.8 +0.7 +0.9 +1.0 (0.18; 1422)          RIGHT +1.5 +1.8 +2.2 +2.2 +2.1 (0.13; 6401)         
6 to 9 mph under                   LEFT -0.5 -0.3 +0.1 +0.3 +0.6 (0.12; 4216)          RIGHT +1.3 +1.5 +1.6 +1.6 +1.7 (0.07; 24064)        
     2026                          LEFT -0.4 -0.3 -0.2 +0.3 +0.8 (0.14; 2827)          RIGHT +0.8 +1.2 +1.2 +1.3 +1.4 (0.11; 9634)         
9 to 12 mph under                  LEFT -0.9 -0.4 -0.1 +0.0 +0.3 (0.12; 4060)          RIGHT +1.0 +1.0 +1.1 +1.3 +1.3 (0.08; 21411)        
     2026                          LEFT -0.9 -0.6 -0.2 +0.2 +0.5 (0.15; 2863)          RIGHT +0.8 +1.0 +0.9 +1.2 +1.4 (0.12; 8512)         
12 to 16 mph under                 LEFT -1.3 -1.1 -1.3 -0.9 -0.6 (0.15; 2544)          RIGHT +1.1 +1.3 +1.4 +1.0 +0.7 (0.10; 12181)        
     2026                          LEFT -0.6 -0.6 -0.2 -0.0 -0.3 (0.19; 1631)          RIGHT +1.0 +0.8 +0.6 +0.6 +0.5 (0.15; 4982)         
16 to 30 mph under                 LEFT -1.0 +0.1 -0.8 -0.4 -0.8 (0.36; 439)           RIGHT +2.4 +1.4 +1.2 +0.9 +0.5 (0.23; 1838)         
     2026                          LEFT too few                                        RIGHT +1.2 +1.2 +0.4 +0.3 +0.4 (0.36; 768)          
-3 to -0.8 ft inside               LEFT +2.7 +2.9 +2.8 +2.4 +2.1 (0.19; 1288)          RIGHT +4.3 +4.1 +3.7 +3.5 +3.2 (0.12; 8928)         
     2026                          LEFT +3.2 +3.3 +2.8 +2.3 +2.3 (0.23; 860)           RIGHT +4.0 +4.2 +3.8 +3.3 +3.2 (0.18; 3296)         
-0.8 to -0.3 ft inside             LEFT +1.6 +1.6 +1.5 +1.5 +1.6 (0.12; 4033)          RIGHT +3.1 +2.9 +2.8 +2.6 +2.4 (0.08; 22566)        
     2026                          LEFT +2.2 +2.1 +1.9 +1.8 +2.0 (0.14; 2559)          RIGHT +2.9 +2.6 +2.5 +2.4 +2.5 (0.12; 9125)         
-0.3 to 0.2 ft inside              LEFT -0.6 -0.4 +0.0 +0.2 +0.5 (0.11; 4751)          RIGHT +1.3 +1.4 +1.3 +1.5 +1.5 (0.07; 24437)        
     2026                          LEFT -0.5 -0.5 -0.3 +0.2 +0.6 (0.13; 3202)          RIGHT +1.1 +1.2 +1.3 +1.3 +1.2 (0.11; 10523)        
0.2 to 0.7 ft inside               LEFT -3.9 -3.0 -2.4 -1.7 -1.5 (0.15; 2584)          RIGHT -1.3 -0.9 -0.5 -0.3 -0.2 (0.09; 13398)        
     2026                          LEFT -3.1 -2.7 -2.3 -2.1 -1.4 (0.18; 1823)          RIGHT -1.3 -1.4 -1.0 -0.8 -0.4 (0.13; 5637)         
0.7 to 3 ft inside                 LEFT -5.5 -5.5 -4.6 -4.2 -3.6 (0.27; 832)           RIGHT -3.7 -3.1 -2.8 -2.2 -2.1 (0.16; 4088)         
     2026                          LEFT -6.5 -5.8 -5.3 -3.9 -3.2 (0.34; 549)           RIGHT -3.9 -2.9 -2.4 -1.9 -1.0 (0.24; 1716)         
0 to 1.6 ft high                   LEFT -0.3 -0.2 -0.4 -0.1 +0.1 (0.17; 1561)          RIGHT +1.3 +1.3 +1.2 +1.1 +0.9 (0.10; 9399)         
     2026                          LEFT -0.2 -0.3 -0.1 -0.1 -0.4 (0.21; 970)           RIGHT +1.3 +1.2 +0.8 +0.8 +0.4 (0.15; 3531)         
1.6 to 2.2 ft high                 LEFT -0.2 -0.1 +0.1 +0.3 +0.4 (0.10; 4877)          RIGHT +1.4 +1.5 +1.4 +1.3 +1.2 (0.07; 26585)        
     2026                          LEFT -0.5 -0.2 +0.1 +0.3 +0.4 (0.13; 3157)          RIGHT +1.1 +1.1 +1.3 +1.3 +1.3 (0.10; 10652)        
2.2 to 2.8 ft high                 LEFT -0.9 -0.4 -0.1 +0.0 +0.3 (0.11; 4980)          RIGHT +1.2 +1.3 +1.6 +1.6 +1.6 (0.08; 26275)        
     2026                          LEFT -0.4 -0.2 +0.0 +0.5 +0.9 (0.13; 3466)          RIGHT +1.0 +1.2 +1.3 +1.3 +1.1 (0.11; 11364)        
2.8 to 3.4 ft high                 LEFT -1.5 -1.1 -0.3 -0.1 +0.1 (0.19; 1871)          RIGHT +1.1 +1.4 +1.7 +1.6 +1.3 (0.13; 10036)        
     2026                          LEFT -0.8 -1.0 -0.4 +0.2 +0.3 (0.23; 1250)          RIGHT +0.6 +1.2 +1.2 +1.1 +1.2 (0.18; 4289)         
3.4 to 6 ft high                   LEFT too few                                        RIGHT +1.4 +1.5 +1.7 +1.1 +1.6 (0.41; 1118)         
     2026                          LEFT too few                                        RIGHT too few                                       
-30 to -10 in of break toward him  LEFT -1.3 -0.9 -0.6 -0.1 +0.2 (0.13; 3414)          RIGHT +1.3 +1.3 +1.4 +1.6 +1.7 (0.08; 19070)        
     2026                          LEFT -0.7 -0.6 -0.0 +0.6 +0.9 (0.15; 2651)          RIGHT +0.7 +1.2 +1.3 +1.5 +1.6 (0.11; 7942)         
-10 to -3 in of break toward him   LEFT -0.8 -0.2 +0.3 +0.5 +0.9 (0.13; 5163)          RIGHT +0.9 +1.1 +1.3 +1.5 +1.4 (0.15; 26594)        
     2026                          LEFT -0.8 -0.5 -0.3 -0.1 +0.5 (0.16; 3249)          RIGHT +0.7 +0.7 +0.8 +0.8 +0.8 (0.20; 9983)         
-3 to 3 in of break toward him     LEFT -0.9 -0.7 -0.2 +0.0 +0.1 (0.13; 3484)          RIGHT +0.9 +1.5 +1.5 +1.5 +1.7 (0.10; 15040)        
     2026                          LEFT -1.1 -0.7 -0.2 +0.1 +0.2 (0.17; 2035)          RIGHT +0.5 +1.0 +1.2 +1.5 +1.5 (0.14; 7051)         
3 to 10 in of break toward him     LEFT -1.7 +0.0 +0.8 +0.4 +0.1 (0.40; 330)           RIGHT +1.5 +1.6 +1.6 +1.7 +1.2 (0.14; 3204)         
     2026                          LEFT too few                                        RIGHT +1.3 +1.1 +1.1 +1.2 +0.7 (0.21; 1265)         
10 to 30 in of break toward him    LEFT +0.5 +0.4 +0.1 -0.1 -0.3 (0.21; 1097)          RIGHT +2.5 +2.2 +1.9 +1.4 +0.9 (0.12; 9509)         
     2026                          LEFT +1.2 +1.0 +0.7 +0.4 +0.4 (0.24; 843)           RIGHT +2.3 +2.2 +1.7 +1.4 +1.2 (0.16; 4056)         
-30 to -6 in of rise               LEFT -1.1 -1.3 -1.3 -0.8 -0.5 (0.19; 1443)          RIGHT +1.2 +1.2 +1.0 +0.6 +0.4 (0.12; 7909)         
     2026                          LEFT -1.5 -1.0 -0.8 -0.3 -0.3 (0.25; 855)           RIGHT +2.3 +1.6 +1.5 +0.7 +1.0 (0.17; 3557)         
-6 to 0 in of rise                 LEFT -0.8 -0.6 -0.2 -0.0 +0.2 (0.13; 3445)          RIGHT +1.1 +1.2 +1.3 +1.2 +1.0 (0.10; 18267)        
     2026                          LEFT -0.4 -0.4 +0.0 +0.5 +0.7 (0.16; 2469)          RIGHT +1.0 +0.8 +1.0 +0.8 +0.9 (0.13; 7057)         
0 to 6 in of rise                  LEFT -0.8 -0.3 +0.1 +0.2 +0.6 (0.10; 5889)          RIGHT +1.2 +1.4 +1.5 +1.5 +1.6 (0.07; 31324)        
     2026                          LEFT -0.6 -0.3 -0.1 +0.3 +0.7 (0.12; 3948)          RIGHT +0.6 +1.0 +1.0 +1.3 +1.2 (0.10; 13009)        
6 to 12 in of rise                 LEFT -0.1 +0.2 +0.4 +0.8 +0.8 (0.15; 2373)          RIGHT +1.4 +1.6 +1.7 +1.9 +2.0 (0.09; 14008)        
     2026                          LEFT +0.3 +0.1 +0.4 +0.6 +0.7 (0.18; 1550)          RIGHT +1.2 +1.4 +1.6 +1.9 +1.9 (0.13; 5973)         
12 to 30 in of rise                LEFT +0.1 +0.1 +0.8 -0.1 -0.4 (0.38; 338)           RIGHT +1.8 +2.3 +1.9 +1.8 +2.1 (0.22; 1909)         
     2026                          LEFT too few                                        RIGHT +1.4 +2.1 +1.9 +1.7 +1.6 (0.35; 701)          
-0.5 to 0.5 strikes                LEFT -1.7 -1.1 -0.5 -0.1 +0.1 (0.14; 3022)          RIGHT +1.0 +1.0 +1.1 +1.2 +1.2 (0.09; 17625)        
     2026                          LEFT -1.0 -1.0 -0.5 -0.3 +0.2 (0.17; 2020)          RIGHT +0.7 +1.0 +1.2 +1.1 +1.1 (0.13; 7030)         
0.5 to 1.5 strikes                 LEFT -0.5 -0.4 +0.0 +0.3 +0.5 (0.11; 4570)          RIGHT +1.2 +1.6 +1.6 +1.6 +1.5 (0.07; 24874)        
     2026                          LEFT -0.8 -0.5 -0.1 +0.4 +0.5 (0.14; 2968)          RIGHT +0.9 +1.2 +1.3 +1.3 +1.3 (0.10; 10233)        
1.5 to 2.5 strikes                 LEFT -0.5 -0.3 +0.0 +0.2 +0.5 (0.10; 5896)          RIGHT +1.3 +1.4 +1.4 +1.5 +1.5 (0.07; 30918)        
     2026                          LEFT -0.2 -0.1 +0.2 +0.5 +0.6 (0.12; 4005)          RIGHT +1.2 +1.3 +1.2 +1.3 +1.3 (0.09; 13034)        

C) Pitches near that pitcher's fastball, by slice
all                                LEFT +0.2 +0.4 +0.6 +0.9 +1.2 (0.05; 19592)         RIGHT +2.4 +2.5 +2.4 +2.4 +2.2 (0.04; 92027)        
     2026                          LEFT +0.3 +0.6 +0.9 +1.2 +1.2 (0.06; 12869)         RIGHT +2.6 +2.6 +2.5 +2.4 +2.4 (0.05; 39989)        
-9 to 0 mph under                  LEFT +0.4 +0.5 +0.6 +0.9 +1.3 (0.07; 10025)         RIGHT +2.5 +2.7 +2.5 +2.5 +2.4 (0.05; 46856)        
     2026                          LEFT +0.4 +0.6 +1.0 +1.2 +1.3 (0.09; 6577)          RIGHT +2.5 +2.6 +2.5 +2.4 +2.4 (0.07; 20340)        
0 to 1.5 mph under                 LEFT +0.1 +0.3 +0.5 +0.8 +0.9 (0.08; 7552)          RIGHT +2.4 +2.3 +2.4 +2.3 +2.1 (0.06; 35366)        
     2026                          LEFT +0.3 +0.6 +0.9 +1.1 +1.1 (0.10; 5067)          RIGHT +2.7 +2.6 +2.5 +2.4 +2.4 (0.08; 15278)        
1.5 to 3 mph under                 LEFT -0.1 +0.2 +0.6 +1.1 +1.6 (0.16; 2014)          RIGHT +2.1 +1.9 +1.8 +2.0 +1.8 (0.11; 9802)         
     2026                          LEFT +0.7 +0.5 +0.3 +0.9 +1.0 (0.20; 1224)          RIGHT +2.7 +2.3 +2.4 +2.7 +2.4 (0.15; 4371)         
-3 to -0.8 ft inside               LEFT +1.2 +2.4 +2.3 +2.5 +2.7 (0.31; 446)           RIGHT +3.2 +3.1 +3.1 +3.3 +3.5 (0.15; 4070)         
     2026                          LEFT too few                                        RIGHT +3.6 +4.0 +4.2 +3.9 +3.4 (0.23; 1550)         
-0.8 to -0.3 ft inside             LEFT +1.4 +1.5 +1.3 +1.3 +1.7 (0.12; 3120)          RIGHT +2.8 +2.8 +2.8 +2.7 +2.3 (0.08; 17902)        
     2026                          LEFT +1.2 +1.3 +1.6 +1.8 +2.1 (0.15; 2122)          RIGHT +2.6 +2.6 +2.6 +2.8 +2.7 (0.11; 7403)         
-0.3 to 0.2 ft inside              LEFT +0.2 +0.3 +0.5 +1.0 +1.2 (0.09; 6501)          RIGHT +2.3 +2.5 +2.4 +2.3 +2.2 (0.06; 30932)        
     2026                          LEFT -0.1 +0.3 +0.9 +1.2 +1.1 (0.11; 4220)          RIGHT +2.5 +2.5 +2.5 +2.4 +2.5 (0.08; 13670)        
0.2 to 0.7 ft inside               LEFT -0.5 -0.1 +0.3 +0.6 +1.0 (0.09; 6294)          RIGHT +2.1 +2.3 +2.3 +2.3 +2.1 (0.07; 26302)        
     2026                          LEFT +0.0 +0.4 +0.6 +0.8 +1.0 (0.11; 4181)          RIGHT +2.6 +2.6 +2.4 +2.2 +2.2 (0.10; 11855)        
0.7 to 3 ft inside                 LEFT -0.8 -0.5 -0.3 +0.0 +0.5 (0.13; 3231)          RIGHT +2.1 +2.1 +2.2 +2.2 +2.2 (0.11; 12821)        
     2026                          LEFT -0.3 -0.3 +0.1 +0.5 +0.9 (0.17; 2049)          RIGHT +2.5 +2.1 +2.4 +2.2 +2.2 (0.16; 5511)         
0 to 1.6 ft high                   LEFT +0.5 +0.9 +1.1 +1.1 +1.7 (0.30; 523)           RIGHT +1.6 +1.8 +1.9 +1.8 +2.0 (0.21; 2486)         
     2026                          LEFT too few                                        RIGHT +2.3 +1.7 +2.0 +2.5 +2.9 (0.32; 957)          
1.6 to 2.2 ft high                 LEFT +0.4 +0.5 +0.8 +1.0 +1.5 (0.11; 3948)          RIGHT +2.1 +2.1 +2.1 +2.2 +1.9 (0.08; 18369)        
     2026                          LEFT +0.6 +0.6 +1.0 +1.4 +1.2 (0.14; 2665)          RIGHT +2.6 +2.5 +2.5 +2.6 +2.5 (0.12; 7874)         
2.2 to 2.8 ft high                 LEFT +0.1 +0.5 +0.8 +1.1 +1.3 (0.08; 8065)          RIGHT +2.3 +2.5 +2.5 +2.4 +2.3 (0.06; 36740)        
     2026                          LEFT +0.3 +0.7 +1.0 +1.1 +1.3 (0.10; 5412)          RIGHT +2.6 +2.7 +2.6 +2.5 +2.3 (0.08; 16205)        
2.8 to 3.4 ft high                 LEFT +0.1 +0.1 +0.2 +0.5 +0.9 (0.09; 5827)          RIGHT +2.7 +2.6 +2.5 +2.4 +2.3 (0.06; 27334)        
     2026                          LEFT +0.2 +0.3 +0.6 +1.1 +1.2 (0.11; 3784)          RIGHT +2.7 +2.4 +2.4 +2.4 +2.4 (0.09; 12051)        
3.4 to 6 ft high                   LEFT +0.4 +0.2 +0.0 +0.5 +0.3 (0.18; 1229)          RIGHT +2.9 +3.0 +2.7 +2.7 +2.6 (0.12; 7098)         
     2026                          LEFT +0.8 +0.5 +0.6 +0.7 +1.3 (0.24; 715)           RIGHT +2.8 +2.8 +2.9 +2.4 +2.6 (0.18; 2902)         
-30 to -10 in of break toward him  LEFT too few                                        RIGHT too few                                       
     2026                          LEFT too few                                        RIGHT too few                                       
-10 to -3 in of break toward him   LEFT too few                                        RIGHT +1.1 +1.4 +1.8 +2.5 +3.0 (0.18; 1352)         
     2026                          LEFT too few                                        RIGHT +1.2 +1.9 +2.8 +3.3 +3.2 (0.34; 422)          
-3 to 3 in of break toward him     LEFT +0.2 +0.7 +0.9 +1.7 +1.9 (0.19; 1202)          RIGHT +1.9 +2.0 +2.3 +2.6 +2.5 (0.11; 8685)         
     2026                          LEFT +0.4 +0.8 +1.3 +1.7 +1.8 (0.24; 802)           RIGHT +1.8 +2.2 +2.4 +2.4 +2.7 (0.17; 3093)         
3 to 10 in of break toward him     LEFT +0.5 +0.6 +0.4 +0.8 +0.9 (0.16; 6140)          RIGHT +2.4 +2.6 +2.0 +1.6 +1.3 (0.26; 33016)        
     2026                          LEFT +0.0 +0.5 +0.7 +1.4 +1.7 (0.22; 3874)          RIGHT +3.4 +3.3 +2.7 +3.1 +2.3 (0.33; 13432)        
10 to 30 in of break toward him    LEFT too few                                        RIGHT too few                                       
     2026                          LEFT too few                                        RIGHT too few                                       
-30 to -6 in of rise               LEFT too few                                        RIGHT too few                                       
     2026                          LEFT too few                                        RIGHT too few                                       
-6 to 0 in of rise                 LEFT -0.2 +0.1 +0.8 +1.8 +1.8 (0.38; 553)           RIGHT +4.5 +4.1 +3.8 +3.4 +3.1 (0.34; 1663)         
     2026                          LEFT too few                                        RIGHT too few                                       
0 to 6 in of rise                  LEFT -0.3 -0.2 -0.2 +0.2 +0.4 (0.15; 2748)          RIGHT +3.0 +3.0 +3.1 +2.6 +2.3 (0.12; 10740)        
     2026                          LEFT +0.1 +0.3 +0.4 +0.6 +0.3 (0.17; 1983)          RIGHT +3.9 +3.6 +3.3 +3.2 +3.0 (0.17; 4585)         
6 to 12 in of rise                 LEFT -0.1 +0.1 +0.3 +0.5 +0.7 (0.09; 5601)          RIGHT +2.8 +2.5 +2.5 +2.2 +1.9 (0.07; 25821)        
     2026                          LEFT +0.1 +0.5 +0.6 +0.9 +1.1 (0.11; 4210)          RIGHT +2.9 +2.7 +2.5 +2.3 +2.0 (0.10; 11963)        
12 to 30 in of rise                LEFT +0.5 +0.6 +0.7 +1.1 +1.4 (0.07; 10555)         RIGHT +2.3 +2.4 +2.3 +2.4 +2.2 (0.04; 53437)        
     2026                          LEFT +0.5 +0.6 +1.0 +1.3 +1.4 (0.08; 6284)          RIGHT +2.3 +2.3 +2.4 +2.3 +2.4 (0.06; 22509)        
-0.5 to 0.5 strikes                LEFT +0.4 +0.7 +0.8 +1.1 +1.5 (0.09; 6508)          RIGHT +2.2 +2.2 +2.2 +2.0 +2.0 (0.06; 30470)        
     2026                          LEFT +0.3 +0.4 +1.0 +1.3 +1.1 (0.11; 4362)          RIGHT +2.5 +2.4 +2.4 +2.4 +2.2 (0.09; 13092)        
0.5 to 1.5 strikes                 LEFT +0.1 +0.2 +0.6 +0.9 +1.1 (0.09; 6635)          RIGHT +2.6 +2.6 +2.5 +2.5 +2.2 (0.06; 30710)        
     2026                          LEFT +0.5 +0.7 +0.5 +1.0 +1.3 (0.10; 4397)          RIGHT +2.7 +2.8 +2.7 +2.7 +2.6 (0.09; 13442)        
1.5 to 2.5 strikes                 LEFT +0.3 +0.3 +0.3 +0.6 +0.8 (0.08; 6449)          RIGHT +2.6 +2.5 +2.5 +2.5 +2.4 (0.06; 30847)        
     2026                          LEFT +0.2 +0.7 +1.1 +1.2 +1.3 (0.11; 4110)          RIGHT +2.6 +2.5 +2.4 +2.4 +2.5 (0.08; 13455)        

D) By how often the hitter sees their own hand that year (mean, error, number of hitters). The league: left-handed hitters see left-handers on 19 percent of pitches, right-handed hitters see right-handers on 64 percent.
2024 and 2025:
  hitters bat right slow | own hand seen 0-12, 12-18, 18-24, 24-32, 32-60, over 60 percent:         .         |         .         |         .         |         .         | +1.20 (0.32) n 68 | +1.30 (0.08) n 278 | ten points more: +0.05 (0.09)
  hitters bat right near | own hand seen 0-12, 12-18, 18-24, 24-32, 32-60, over 60 percent:         .         |         .         |         .         |         .         | +1.93 (0.19) n 68 | +2.46 (0.08) n 284 | ten points more: +0.24 (0.08)
  hitters bat left  slow | own hand seen 0-12, 12-18, 18-24, 24-32, 32-60, over 60 percent: -0.42 (0.44) n 23 | -0.20 (0.22) n 53 | -0.49 (0.20) n 48 | -0.03 (0.19) n 55 |         .         |         .         | ten points more: +0.24 (0.18)
  hitters bat left  near | own hand seen 0-12, 12-18, 18-24, 24-32, 32-60, over 60 percent: +0.65 (0.52) n 27 | +0.24 (0.21) n 58 | +0.65 (0.23) n 51 | +1.03 (0.17) n 56 |         .         |         .         | ten points more: +0.30 (0.17)
2026:
  hitters bat right slow | own hand seen 0-12, 12-18, 18-24, 24-32, 32-60, over 60 percent:         .         |         .         |         .         |         .         | +0.65 (0.23) n 89 | +1.21 (0.10) n 181 | ten points more: +0.25 (0.09)
  hitters bat right near | own hand seen 0-12, 12-18, 18-24, 24-32, 32-60, over 60 percent:         .         |         .         |         .         |         .         | +2.14 (0.19) n 91 | +2.66 (0.11) n 181 | ten points more: +0.31 (0.09)
  hitters bat left  slow | own hand seen 0-12, 12-18, 18-24, 24-32, 32-60, over 60 percent: -0.12 (0.53) n 14 | -0.44 (0.37) n 34 | -0.50 (0.28) n 30 | +0.07 (0.18) n 59 | +0.20 (0.35) n 28 |         .         | ten points more: +0.44 (0.20)
  hitters bat left  near | own hand seen 0-12, 12-18, 18-24, 24-32, 32-60, over 60 percent: +0.53 (0.51) n 18 | +0.07 (0.28) n 37 | -0.24 (0.28) n 32 | +1.32 (0.15) n 60 | +1.42 (0.24) n 28 |         .         | ten points more: +0.73 (0.15)

E) The same slow swings, own hand less other (bat speed in mph, swing length in feet, tilt in degrees, misses)
2024 and 2025:
  right bat_speed -0.70 | swing_length -0.08 | swing_path_tilt -1.32 | misses of 100 +0.5
  left  bat_speed -1.35 | swing_length -0.13 | swing_path_tilt -1.67 | misses of 100 +4.6
2026:
  right bat_speed -0.68 | swing_length -0.08 | swing_path_tilt -1.27 | misses of 100 +1.4
  left  bat_speed -1.39 | swing_length -0.11 | swing_path_tilt -1.47 | misses of 100 +3.5

=== WHAT I HAVE TRIED ===
1. Release side, release height, arm angle, crossing angle and drop at the plate, break, rise, their products, pitch sequence, how surprising the pitch is, times seen: none closes the gap between the two mirror groups. Learned inside groups, all together take the 24 cells (kind x both hands) from 1.18 to 1.02 inches apart.
2. FOUND, a part: how far a pitch moves sideways past that pitcher's own fastball sets what a foot inside is worth (about 1.1 inches out in front for each foot inside and 10 inches of movement, much the same in all four hand pairs and in 2026). It explains the crossing pattern in B by side of the plate. It is the same for both mirror groups, so it can't explain the gap between them.
3. FOUND, a smaller part: hitters who see more of their own hand meet it farther out (D). Near the fastball that could explain nearly half the gap between the groups; on slow pitches about a tenth. The same hitter from one year to the next says +0.5 inches for a whole share more (error 0.3), so I am not sure it is learning and not selection.
4. With both in the simulator, the one cell still wrong for certain is left v left SINKERS: we meet them .5 to 1 inch too far out.

=== WHAT I NEED ===
1. The cause or causes, ranked, each with how sure you are and the evidence (say if it is a study, a coach's view or your reasoning). I have wondered about: left-handers' sinkers and breaking balls being different in a way my list misses; a stance or stride a left-handed hitter changes against left-handers; giving up on pulling (a chosen approach); picking the ball up late because of where it comes from; managers' choice of who faces left-handers; a camera error by side of the plate. These are guesses.
2. For each cause: which rows above it explains, which it doesn't, and what I could measure in public Statcast data to prove it wrong.
3. Is a left-handed hitter's stance (depth in the box, open or closed, distance from the plate) different against left-handers? Any published figures.
4. Why sinkers most of all?
5. Which number above is most likely to mislead me, and why?

=== THE ANSWER IN SHORT, AND THE ARCHITECT'S TESTS (Dec 28, 2026; state.md 558b) ===
The answer (the owner pasted it; a second draft that corrected its own first): (0) a framing check: "own hand less other hand" can't tell a thing every hitter does against left-handed pitchers from a thing only left on left does; look at the four cells themselves. Causes, ranked: (1) left-handed pitchers are picked up later by everyone, and left-handed hitters see them least; (2) a defensive, stay-back swing left on left (slower, shorter, less pull); (3) sinkers' own: jammed inside, set for the slider away, late movement, and a regression that holds break and release side across hands that don't overlap; (4) missed swings left out, and who is let to face left-handers; (5) eye or hand dominance, unlikely; (6) cameras, very unlikely. Most misleading number, it says: the sinker gap read as left-on-left only, and the table by share of a hand seen.

My tests (`tools/lib/audit/r24arch/lvl562.py`, `lvl562b.py`, `lvl562c.py`, outputs in `out/`; 707,674 touched swings of 2024 to 2026 with bat speed 60 up; y = inches out in front; "gap" = right-handed hitters' own-less-other minus left-handed hitters'):
- THE PUZZLE IS NARROWER THAN THE QUESTION SAID. Inside the same hitter with nothing else held, the gap is +1.19 (.19) on sinkers and nil or the other way on every other kind (four-seam -.39, cutter -2.1, slider -.6, curve +.3, change -1.9). With the place held and speed taken against the pitcher's own fastball: sinker +.97; four-seam +.01, slider -.02, curve +.36, change -.38, cutter -.53. The gap "in every kind" of table A comes from holding break and release point across hands that don't overlap, and speed as thrown: its warning (3, artifact) is right in kind.
- (1) NOT SUPPORTED. "Left-handers' pitches are met .6 to 1.2 in deeper by everyone at the same speed" is true with speed as thrown (my first cut) and gone with speed against the pitcher's own fastball (four-seam .00, slider +.01, curve -.18, change +.19; sinker -.48): left-handers throw 1.5 mph slower and a hitter times the pitcher, not the speed. Switch hitters, the same body in both other-hand cells: -.05 to -.79 (each +-.4) with speed as thrown. The sinker gap doesn't shrink the second and third time through (.82, 1.24, 1.15) and is smallest with no strikes (.56; 1.56 and 1.53 with one and two), the reverse of a late pick-up.
- (2) SUPPORTED IN PART, MEASURED. At the same depth, left-handed hitters swing .75 mph (.07) slower than right-handed ones do against their own hand on slow kinds and .44 (.08) on sinkers, and the bat points .5 to 1.0 degrees less to pull at the same depth and place (sinker .65, four-seam .95, slider .47). The sinker gap is nil on swings of 72 mph up (+.14 (.21)), though a deep meeting itself lowers the bat's measured speed, so that cut selects on the result.
- (3) THE SINKER, MEASURED: in a matched box (middle of the plate, 90 to 95 mph, like rise and run, nothing regressed) the gap is +2.05 (.31), so it is no artifact; it grows from +.4 away to +1.3 to +1.65 over the middle and in; left-handed hitters meet sinkers .88 in (.27) deeper from left-handers who throw sliders to them on 25 of 100 pitches or more than from those under 15 (right-handed hitters .35 (.19)); exit speed on inside own-hand sinkers falls 2.2 mph (.8) more for left-handed hitters. In levels, at the same place, the own-hand cells are alike (R v R -.53, L v L -.70) and the other-hand cells differ (L v R +1.19, R v L +.39): the contrast is the left-handed hitter's, not one cell's.
- (4) Missed swings put back: sinkers the same (+1.19 to +1.27); sliders move .5 in for left-handed hitters (a real truncation there, small).
- What each hand throws to its own: left to left four-seam 27, sinker 26, slider 32, change 3.5; right to right 28, 21, 30, 7. Much alike, so the mix alone isn't it.
- Not tested: late movement (spin axis against movement), throwing hand of the hitter, parks, Savant's stance page by pitcher's hand (its file address wasn't found).
