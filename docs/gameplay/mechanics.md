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

## What fits the game (suggested)
1. **Real, sized on MLB:** arm slot (winter); Swing Path; swing length, new to the engine; stance, small.
2. **For show, from the player's own look:** leg kick or toe tap, tall or drop, arm path. They can't be seen in public MLB data (`player-model.md` section 4, the bar).
3. **For the injury pass, after R:** arm path and tall or drop, to be read at the source first.
4. **Not a dial:** contact point. By the numbers it only helps, so there's no price to pay; more likely it follows good timing (*hypothesis*).
5. **Coaches' names on real numbers:** "stay short", "get it in the air", "drop down" are the words; the dial moves what is measured.

*Limits:* players change for reasons (a bad year, an injury), and these are links, not experiments. Small effects can hide in results.
