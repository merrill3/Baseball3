# Pitching and hitting mechanics: what exists, what is known, what fits the game

*Dec 24, 2026; the owner asked for it in the adjusting talk ("Look them up on the web, their mechanisms, what types exist, pros and cons, how that applies to mlb data and our game"). Research by the architect. **Measured** = our own work on MLB's pitches (`tools/lib/audit/r24arch/mechanics/`, rules written before the results; an effect counts past 3 standard errors). **Read** = from a search summary; the studies' own pages turned the reader away, so check a number at the source before the engine leans on it. Nothing here is decided.*

## In short
- **Most style debates have no clear winner.** What a change does to the ball or the bat is easy to see; what it does to results mostly isn't.
- **Almost every real effect is a trade,** which is what the owner chose for big leaguers.
- Public MLB data shows arm slot, extension, release point, bat speed, swing length, attack angle, tilt, contact point and stance. It doesn't show leg kick, tempo, arm path, hips or knees.

## Hitting
| Part | Types | For | Against | What we know |
|---|---|---|---|---|
| **Weight shift** | rotational (turn around the hips) / linear (move forward into the ball) | power from the turn / rhythm and coverage | the same in reverse, by the coaches' account | *Read:* nine softball players, both ways: weight moved differently, the ball came off no faster ([MIT](https://dspace.mit.edu/handle/1721.1/107866)). Real swings do both: weight goes back, then hips turn before shoulders ([Welch 1995, record](https://katalog.lib.cas.cz/KNAV/EdsRecord/edsair,edsair.doi.dedup.....9bcab1362f9d0c40858134687ee0a210)) |
| **Front foot** | leg kick / toe tap / no stride | kick: a built-in trigger and momentum; tap or none: quiet, compact | kick: more to time, weight can stay back; quiet: less momentum | *Read:* no league-wide study found. Harper in 2021 used both with like results ([MLB.com](https://www.mlb.com/news/bryce-harper-s-two-different-swings); [FanGraphs' primer](https://blogs.fangraphs.com/a-visual-scouting-primer-hitting-part-one)) |
| **Attack angle** (our Swing Path) | flatter / steeper upward | steeper: ball in the air | steeper: more misses | ***Measured***, below. MLB calls 5 to 20 degrees ideal ([glossary](https://www.mlb.com/glossary/statcast/ideal-attack-angle)) |
| **Swing length** | short / long | long: bat speed | long: more misses | ***Measured***, below. *Read:* shortening up with two strikes can cut strikeouts ([Rice, 2026](https://news.rice.edu/news/2026/should-hitters-change-their-swing-based-count-rice-study-weighs)) |
| **Contact point** | out front / deep | front: pulled fly balls; deep: all fields, more time | front: easier to fool | ***Measured***, below; [MLB.com](https://www.mlb.com/news/why-batters-do-damage-when-they-hit-the-ball-out-front) |
| **Tilt** | flat / steep bat | suits low or high pitches (*hypothesis*) | the other pitches | *Measured:* nothing clear when a hitter changes it |
| **Stance** | wide or narrow, open or closed | personal | personal | *Measured:* small, either way (`docs/overhaul/player-model.md` section 4) |

**When the same hitter changes** (*measured*, 621 pairs of seasons, 364 hitters, 2024-26; the four other swing numbers held; the second figure reads the swing on contact only, because a miss bends it):
| A usual change | Bat speed, mph | Whiffs, points | Strikeouts, points | Launch angle | Expected wOBA |
|---|---|---|---|---|---|
| Attack angle 1.8 degrees steeper | none | **+1.5 / +1.4** | **+1.4 / +1.2** | **+0.7 / +0.6** | none seen |
| Swing 1.7 in longer | **+0.4** | +0.3 (2.5 and 2.1 SE) | +0.3 (short of the bar) | none | none seen |
| Contact 1.7 in farther out front | **+0.2** | **-0.4** / -0.3 (3.1 and 2.3 SE) | -0.4 / -0.3 (short) | **+0.8 / +0.9** | none seen |

## Pitching
| Part | Types | For | Against | What we know |
|---|---|---|---|---|
| **Arm slot** | overhand, three-quarter, sidearm, submarine | high: ride; low: run on fastballs, an odd look | each gives up the other | ***Measured***, below. *Read:* college pitchers threw equally hard from every slot ([VeloU](https://www.velouniversity.com/post/lower-arm-slots-a-better-way-to-throw-without-sacrificing-velocity), a training business) |
| **Lower half** | tall and fall / drop and drive | tall: height, a steep pitch; drive: push off the leg, a low release | *Read, 2019, 660 MLB pitchers:* 112 arm injuries among 412 tall-and-fall, 38 among 248 drop-and-drive ([study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9561669)). It shows a link, not a cause | *Read, college:* moving the body more, up or down, went with speed; no more elbow load ([study](https://digitalscholar.lsuhsc.edu/soah_facpubs/58)) |
| **Front knee** | firm / soft | firm: speed | little seen | *Read, 322 professionals:* straightening it goes with speed, not with elbow load ([PMC9720809](https://pmc.ncbi.nlm.nih.gov/articles/PMC9720809)) |
| **Arm path** | short / long | short: less elbow load | short: less speed | *Read, 320 professionals:* a 30 cm longer path, about 0.8 mph more and slightly more load ([study](https://pubmed.ncbi.nlm.nih.gov/38045766/)); another found no link with load ([abstract](https://index.mirasmart.com/aaos2023/PDFfiles/AAOS2023-003276.PDF)) |
| **Hips before shoulders** | early / late separation | speed | bad timing loads the arm | *Read, college:* a weak link with speed, different for each pitcher ([study](https://pubmed.ncbi.nlm.nih.gov/41389727/)) |

**When the same pitcher changes slot** (*measured*, 1,559 pairs of seasons, 728 pitchers, 2022-26). 5 degrees or more happens in 11 % of pairs, 10 or more in 1 %. For each **5 degrees lower:**
| | Ride, in | Run toward the arm side, in |
|---|---|---|
| Four-seamer | **-0.6** | **+1.0** |
| Sinker | **-1.2** (more sink) | **+0.4** |
| Changeup | **-1.1** | **+0.3** |
| Curve | **+0.6** (less drop) | **-0.7** (more sweep) |
| Sweeper | **+0.9** (less drop) | no clear change |

- **Four-seam speed: no change** (sinkers lose 0.2 mph).
- **Results: none seen,** neither on average nor either way: whiffs -0.4 points (2.3 SE), expected wOBA 0.1 ± 1.4, run value 0. So a new slot reshapes every pitch, and whether that is worth it depends on the pitches. *This corrects the talk:* a lower slot adds run, not sweep on the sweeper, and it isn't by itself a career-saver.
- 2021 is left out: its angles read 4 degrees higher across the league.

## Types of movement (second round, Dec 24; the owner's examples)
**Muncy's step** (*read:* a small step back with the back foot, from a trip to Colorado in 2022, for timing; dropped over the winter, brought back in April 2023: [Dodger Blue](https://dodgerblue.com/dodgers-news-max-muncy-step-back-immediate-solution-struggles/2023/04/12). No report of a toe tap found). *Measured,* 2022 split at July 28 (the date is ours, from the first game in Colorado): wOBA .287 to .371, expected .326 to .371 (1.4 SE), exit speed 88.4 to 91.9 mph (2.2 SE), whiffs a swing 26.6 to 25.7. It fits the story; it can't prove it: one hitter, picked because it worked, who was also coming back from an elbow injury.

**Is timing a trait?** (*measured*, `timing.py`: how far each swing meets the ball from the hitter's usual place, the pitch taken out; 2024-26, 620 pairs of seasons.) Yes: the spread is 7.7 in, steady inside a season (0.83) and from one to the next (0.78), so real changes are small. When it widens by a usual change, whiffs rise 0.5 points (4.1 SE), but that goes away on contact swings alone (-0.1), and a miss itself bends the reading. **Open, not proven.** The engine already holds a hidden timing consistency and an early or late lean for each hitter (`timingCons`, `timingLean`).

**Pitchers** (slot, shoulder height at release and extension are Savant's, 2025-26, 376 pitchers with 600+ pitches; percentiles in brackets):
| Type | Example | What is known |
|---|---|---|
| **Glider** (low kick, hips swing forward) | Yamamoto: slot 42 degrees (64), shoulder 4.1 ft (17), extension 6.5 ft (62) | *Read:* a low kick, not a slide step, with more hip swing and pelvis turn than most; the gain is unproven ([Under the Knife](https://undertheknife.substack.com/p/utk-special-1824)) |
| **Low-slot hip turner** | Webb 21 degrees (9), Sale 10 (2) | *Read, professionals, 30 overhand, 156 three-quarter, 21 sidearm:* sidearmers turned the pelvis fastest and leaned least ([study](https://scholars.csus.edu/esploro/outputs/journalArticle/Differences-Among-Overhand-3-Quarter-and-Sidearm/99257880232301671)). The owner was right |
| **Twister** (full turn, huge stride) | Lincecum | *Read:* stride 129 % of height, outstanding hip-to-shoulder separation, hard to repeat ([Baseball Prospectus](https://www.baseballprospectus.com/?p=16678), [Bleacher Report](https://bleacherreport.com/articles/1364048-how-tim-lincecum-can-regain-his-former-self-in-time-for-2013-part-2)) |
| **Loose whip arm** | Pedro Martinez | *Read:* a low slot, the arm in line with the turning shoulders ([Tread](https://treadathletics.com/plane-of-rotation/)) |
| **Leg driver** | Chapman (the owner's) | no measured source found |

Lower shoulders go with longer extension (r -0.27): "drop and drive" can be half seen in public data. *Read:* 60 college pitchers sorted by how their joints work together fell into three groups with no difference in pitching results ([Auburn](https://etd.auburn.edu/handle/10415/10183)): **many ways to get there, none best.**

**Hitters** (swing tracking 2025-26, percentiles in brackets; the type names are Claude's):
| Type | Example |
|---|---|
| **Long and powerful** | Machado: length 7.8 ft (93), bat speed 73.8 (87); T. Hernandez: 7.8 (90), 71.9 (64); Judge: 8.1 (98), 75.8 (97) |
| **Out front and up** | Muncy: contact farthest front (99), attack angle 16.8 degrees (98) |
| **Deep and waiting** | Soto: contact depth (3); Freeman: (8), the steepest tilt (100) |
| **Short and quick** | Arraez: 5.8 ft (0), 62.2 mph (0) |

Hip turn itself isn't in public MLB data, so "Machado is hip-driven" can't be checked; the long, fast swing can.

## Who does a change suit? (third round, Dec 24)
*Measured* (`fit.py`, the same pairs of seasons): does a trait known beforehand tell whom a change helps? 54 reads of change x trait, so one or two past 2 SE is luck; the bar is 3.
- **Hitters, a longer swing: yes, a little.** Exit speed gains less, or falls, for hitters who strike out a lot (-0.24 mph for each SD of change and of trait, 4.0 SE) and who swing steeply up (-0.19, 3.1 SE); steep tilt just short (2.9). Expected wOBA leans the same way (2.2 SE for strikeouts), short of the bar. So a longer swing suits flat, low-strikeout hitters best.
- **Hitters, a steeper swing:** nothing past the bar.
- **Pitchers, a new arm slot:** nothing. Slot, release height (a stand-in for height), extension, speed, sinker share and breaking share don't tell who gains. Bigger changes either way went with a lower expected wOBA (2.8 SE), short of the bar, and pitchers choose who changes.
- Build, height itself and weaknesses against a pitch weren't tested. How strongly they count would be the game's design.

## What fits the game (suggested)
1. **Real, sized on MLB:** arm slot (winter); Swing Path; swing length, new to the engine; stance, small.
2. **For show, from the player's own look** (*being debated, see the types above*)**:** leg kick or toe tap, tall or drop, arm path. They can't be seen in public MLB data (`player-model.md` section 4, the bar).
3. **For the injury pass, after R:** arm path and tall or drop, to be read at the source first.
4. **Not a dial:** contact point. By the numbers it only helps, so there's no price to pay; more likely it follows good timing (*hypothesis*).
5. **Coaches' names on real numbers:** "stay short", "get it in the air", "drop down" are the words; the dial moves what is measured.

*Limits:* players change for reasons (a bad year, an injury), and these are links, not experiments. Small effects can hide in results.
