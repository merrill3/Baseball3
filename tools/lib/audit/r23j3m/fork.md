# R2.3j3m: the fork and the rules, written before any number of this packet was read

Question (narrowed by the second reader, phase2-r23.md 1y "j3m's fixes"): what in the j3b contact chain makes the combined engine's
(j3b3 + r6 + the rest of j3s's closest patch) infield hits exceed the head's, in level and in Speed's slope? The head's own ~1.35x
MLB level is pre-existing and not asked about. (b)'s MLB side and (c) the crossing are dropped (the reader's fixes).

Arms (arms.js): the combined engine with each j3b part set back to its head value alone, an all-off arm, the all-on ('comb'), the head.
Games: 3 seeds (55, 56, 57; run.js header gives the string mapping) x 3 lineups (Speed 30 / 50 / 70) x G games each (G = 3000).
Measures per arm: (1) infield-hit level = ifh / bip at Speed 50 (bip_out, speed.js's definition, and bip_in, Session 20's with HBP and CI);
(2) Speed's slope = (ifh% at 70 - ifh% at 30) / (ft/s at 70 - ft/s at 30), both yardsticks; (3) the 70-90 mph grounders' share of fair balls
(Speed 50 contacts). SE: the SD of the three seeds' values / sqrt(3), combined (quadrature) with the binomial SE of the pooled count
where a seed SD would be unreliable; the larger of the two is reported. Differences between arms use the same seeds (common random
numbers), so the SE of a difference is the SD of the three paired differences / sqrt(3).

Definitions: "j3b3's added infield-hit excess" = comb - head on each of (level at Speed 50, slope). A part "grows the band" if
setting it back lowers the 70-90 share by >= 1 point AND >= 2 SE (of the paired difference). A part "removes a share s of the excess" =
(comb - arm) / (comb - head), with its SE from the paired differences.

THE FORK, with numbers (pre-set):
 (i)   one or two parts (a pair arm is run for the top two singles) set back remove >= 2/3 of the added excess, in level AND slope
       (each with its SE; if the two disagree the weaker governs): those parts are the contact fix, named for a later build.
 (ii)  no single part or pair removes >= 1/3 of the added excess: j3b3's addition is diffuse; ship j3b3 with the caveat, and the whole
       infield-hit gap goes to a later contact and fielding pass.
 (iii) between (some part or pair removes between 1/3 and 2/3): both are named, the owner rules.
 Whether the 70-90 band is tied to the infield-hit excess: only if (i) or (iii) names a part that grows the band AND removes >= 1/3 of the
 excess; otherwise the band stays a hypothesis (R3). If 'alloff' does not land within 2 SE of the head on the level, the arms do not
 sum to the combined engine's difference (the patch's other code moves it): said, and the shares are read against comb - alloff
 instead, with both denominators shown.
Also read, not gated: DP rate, runs. A negative share (a part's back-off raises the excess) is reported as it is.
No lever is shipped; js/ and tune.js on the branch are untouched.

## Addendum, after the single arms were read and before any pair arm was (Claude's default)
Singles read: the combined engine's excess over the head (level +0.76, slope +0.22 points a ft/s on the speed.js yardstick). 'alloff' lands
on the head (88 % / 108 % of the excess), so the parts sum to it and the shares are read against comb - head. No single part removed
2/3 of both. The pair rule ("the top two singles") is applied to each metric, so two pairs run, seeds 55-57, G = 3000:
'no_attack+reach' (top two on level: 72 %, 49 %) and 'no_attack+depthPull' (top two on slope: depthPull 65 %, attack 45 %).
No_pathPull and no_pathDepth read exactly 0: the average test lineup's Swing Path is 0 (a pathPull / pathDepth term is a x swingPath
term), so the average pair can't see them; said in the report, not a finding about those parts.
