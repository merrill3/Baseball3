// The Library's Reference (M3 step 3.2 task 5, Session 57; the page map in docs/look/library/notes.md): every rating, stat and
// rule the game shows, each with an address ('stats/woba'), in short plain text drawn from DESIGN.md (M8 finishes the text).
// It opens without a franchise, so nothing here needs a league; league(addr, C) adds this season's league value when one is
// loaded. Logic file: no DOM.
//
//   B3.reference.get(addr)        an entry or null. An entry: { addr, shelf ('ratings' | 'stats' | 'rules'), id, name,
//                                 short (one line), text (a short paragraph), how (stats: how it's figured), good (what's good),
//                                 ladder (ratings: { stat, unit, at: [values at 20, 30, 50, 70, 89] } when DESIGN.md section 10
//                                 gives the rating's own stat there), pairs ([addrs] of ratings it pairs with), see ([addrs]) }
//   B3.reference.shelf(name)      a shelf's entries, A to Z
//   B3.reference.all()            every entry, A to Z by name
//   B3.reference.SHELVES          [{ k, name, line }] in the Library's order
//   B3.reference.league(addr, C)  this season's league value as text ('.247', '4.12') from B3.stats.constants' C, or null
//   B3.reference.LADDER           the rating levels a ladder lists: [20, 30, 50, 70, 89] (R2.0a, the 50 anchor: the real
//                                 ladder's worst, 5th percentile, median, 95th and best; the worst sits at the floor, 20)
//
// Every wording and choice here is Claude's default (Session 57) unless it quotes an owner's choice from DESIGN.md.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  const SHELVES = [
    { k: 'ratings', name: 'Ratings', line: 'Every rating on the 20–99 scale: what it does and what 50 means.' },
    { k: 'stats', name: 'Stats', line: 'Every stat in the tables: what it measures, how it\'s figured, what\'s good.' },
    { k: 'rules', name: 'Rules', line: 'The season, tiebreakers, the postseason, rosters, injuries and positions.' }
  ];
  const LADDER = [20, 30, 50, 70, 89];
  const by = {};
  const list = [];
  function add(shelf, id, name, o) {
    const e = Object.assign({ addr: shelf + '/' + id, shelf: shelf, id: id, name: name, short: '', text: '', how: null, good: null,
      ladder: null, pairs: [], see: [] }, o);
    if (by[e.addr]) throw new Error('two Reference entries at ' + e.addr);
    by[e.addr] = e;
    list.push(e);
  }
  // A stat: [id, name, short, text, how, good, see]
  function stat(id, name, short, text, how, good, see) { add('stats', id, name, { short: short, text: text, how: how || null, good: good || null, see: see || [] }); }
  // A rating: [id, name, short, text, ladder, pairs, see]
  function rating(id, name, short, text, ladder, pairs, see) { add('ratings', id, name, { short: short, text: text, ladder: ladder || null, pairs: pairs || [], see: see || [] }); }
  function rule(id, name, short, text, see) { add('rules', id, name, { short: short, text: text, see: see || [] }); }
  // own: { levels, avg } for a rating with levels of its own (Stamina: an average starter 50, relievers about 10-20); else LADDER and 50.
  const lad = (stat, unit, at, own) => ({ stat: stat, unit: unit, at: at, levels: own ? own.levels : LADDER, avg: own && own.avg ? own.avg : 50 });

  // ---- Ratings (DESIGN.md section 10) ----
  rating('scale', 'The 1–99 scale', 'How every rating reads: 50 is an average big-leaguer.',
    'Every rating runs from 1 to 99, and 50 is an average big-leaguer. Each rating\'s own stat follows real players, about 12 points a standard deviation: 40 and 60 are about the bottom and top fifth, 30 and 70 the bottom and top 5%, and the best real player in a skill reaches the high 80s. 20 is about the worst big-leaguer; below it is room for players not yet ready for the big leagues, and the 90s are past any real player. Overall uses a 20–99 range and the same 50 for average, but it counts a player\'s value, not one skill. A point of each rating is worth about the same, except where realism says otherwise (Arm and Baserunning count about half).',
    null, [], ['stats/overall', 'ratings/tendencies']);
  // R2.2s (owner's choice, Dec 12: the Contact / Barrel split; the words Claude's default).
  rating('contact', 'Contact', 'Getting the bat to the ball: fewer whiffs and strikeouts.',
    'A swing can miss in two ways: when and where. Contact covers both: how close the bat comes to the ball\'s height and line, and how well the swing is timed, including against velocity. Good Contact means fewer whiffs and strikeouts and more balls in play. How hard those balls are hit is Barrel\'s job, not Contact\'s.',
    null, ['ratings/barrel', 'ratings/rawpower'], ['stats/whiff', 'stats/k-pct']);
  rating('barrel', 'Barrel', 'The quality of contact: more balls squared up.',
    'Barrel is how well the bat meets the ball once it gets there: a good Barrel squares more balls up, so they keep more of the swing\'s exit speed and go for more extra-base hits. Of the hitting skills it is worth the most for each point, with Raw Power. Getting the bat to the ball at all is Contact, and the angle the ball leaves at is Launch. (Not the same thing as the Barrel % stat, which counts balls hit hard at the best launch angles.)',
    null, ['ratings/contact', 'ratings/rawpower', 'ratings/launch'], ['stats/squared-up', 'stats/barrel']);
  rating('timing', 'Timing', 'Retired in the ratings overhaul: now part of Contact.',
    'Timing was retired in the ratings overhaul. The when of a swing now belongs to Contact, which also keeps how close the bat comes to the ball.',
    null, ['ratings/contact'], ['stats/whiff']);
  rating('launch', 'Launch', 'A tight launch-angle band: fewer popups and topped grounders.',
    'Launch is the up-and-down part of contact: it keeps a hitter\'s batted balls in a tight band of launch angles, so fewer pop-ups (balls hit higher than 50 degrees) and fewer balls beaten into the ground, and it steers a mishit\'s direction (spray control). It doesn\'t change how hard the ball is hit. Where the band sits is the hitter\'s swing path (a tendency), not Launch.',
    null, ['ratings/tendencies', 'ratings/batcontrol'], ['stats/launch-angle-spread']);
  // R2.2f (spec 2, charter rule 3; the words and the weights Claude's default): the display rollup.
  rating('batcontrol', 'Bat Control', 'A summary of Contact, Barrel and Launch: how well a hitter handles the bat.',
    'Bat Control is not a rating of its own: it sums up Contact, Barrel and Launch, weighted by what each is worth to real hitters (Barrel the most, then Contact, then Launch). The player page shows it after Launch, in italics, as a summary. It isn\'t stored and isn\'t in the overall, which counts the three ratings themselves.',
    null, ['ratings/contact', 'ratings/barrel', 'ratings/launch'], ['stats/squared-up', 'stats/whiff']);
  rating('rawpower', 'Raw Power', 'Bat speed: how hard the ball can be hit at best.',
    'Raw Power is bat speed and the top exit speed it allows, nothing else. It is a ceiling: Barrel decides how much of it each ball in play gets. A harder swing has real costs, sized to real hitters: a faster bat costs a little accuracy, and power hitters whiff a little more.',
    lad('Average bat speed', 'mph', [62.4, 67.3, 71.7, 76.1, 81.2]), ['ratings/barrel', 'ratings/tendencies'], ['stats/iso', 'stats/hr', 'stats/barrel']);
  rating('vision', 'Vision', 'Reading the pitch early: fooled less by breaking and off-speed pitches.',
    'Vision is reading the pitch out of the hand: a good reader is fooled less by break and changes of speed, chases fewer pitches that look like strikes, and tracks an off-speed pitch\'s late break. (It was called Recognition.)',
    lad('Off-speed chase minus fastball chase', 'points', [21.4, 12.0, 3.3, -3.0, -9.0]), ['ratings/discipline', 'ratings/arsenal'], ['stats/strike-looking-chase', 'stats/chase']);
  rating('discipline', 'Discipline', 'Swing-or-take judgment in and near the zone, by the count.',
    'Discipline is judgment: swinging at the right pitches for the count and taking the rest. It shows in walks and in the run value of swing decisions. With good Discipline, a high Aggressiveness pays off; with poor Discipline, a patient approach is safer.',
    null, ['ratings/vision', 'ratings/tendencies'], ['stats/bb-pct', 'stats/swing-decision-run-value']);
  rating('speed', 'Speed', 'Raw sprint speed: infield hits, extra bases, steals and range.',
    'Speed is raw sprint speed. Each foot per second does what it does in real baseball: more infield hits, more extra bases and steals, and more range in the field. It is worth most in center field and least at DH, where it only runs.',
    lad('Sprint speed', 'ft/s', [22.1, 25.0, 27.5, 29.4, 30.5]), ['ratings/baserunning', 'ratings/range'], ['stats/sb', 'stats/baserunning-runs']);
  rating('baserunning', 'Baserunning', 'Reads, jumps and judgment on the bases.',
    'Baserunning is the runner\'s reads and jumps: extra bases taken, steal success and fewer outs on the bases. How bold a runner is about taking a base is the same for everyone; Baserunning is how well the runner does it. A point is worth about half a point of a hitting rating.',
    null, ['ratings/speed'], ['stats/baserunning-runs', 'stats/sb', 'stats/cs']);
  rating('range', 'Range', 'A fielder\'s first step and route: the balls reached.',
    'Range is a fielder\'s first step and route, so how many balls become outs. It is worth most at shortstop and in center field. Speed helps it too.',
    lad('Outs above average a season at shortstop', 'outs', [-14, -8, 0, 9, 22]), ['ratings/speed', 'ratings/hands'], ['stats/fielding-runs', 'rules/positions']);
  rating('hands', 'Hands', 'Clean catches, transfers and a quick release: errors and double plays.',
    'Hands is catching the ball cleanly and getting rid of it: fewer errors, more double plays turned, and a catcher\'s quick release on a steal. Its key spot is shortstop; second, third and catcher count a little less.',
    null, ['ratings/range', 'ratings/arm'], ['stats/e', 'stats/fpct']);
  rating('arm', 'Arm', 'Throwing strength, against the position\'s average arm, in mph.',
    'Arm is throwing strength, measured against the position\'s average arm. It matters most in right field and at catcher, where with Hands\' quick release it throws out base stealers. A point is worth about half a point of a hitting rating.',
    lad('Throw speed against the position\'s average', 'mph', [-9.9, -5.6, 0, 6.3, 10.4]), ['ratings/hands'], ['stats/fielding-runs']);
  rating('framing', 'Framing', 'A catcher\'s knack for getting borderline pitches called strikes.',
    'Framing is the catcher\'s skill at presenting borderline pitches so they are called strikes. Only catchers have it, and it counts in their WAR as framing runs.',
    null, [], ['stats/framing-runs']);
  // R2.3k2a (owner's choice, Dec 18: Game Calling is its own shown catcher rating, unmeasured, at the floor). The words are the
  // architect's (Claude's default); the last sentence, while the rating is inert, is this packet's (Claude's default, as Craftiness's).
  rating('gamecalling', 'Game Calling', 'A catcher\'s knack for calling a game: which pitch comes next.',
    'Game Calling is a catcher\'s knack for calling a game: which pitch comes next. It helps a pitcher with less feel for sequencing most. It is not measured against MLB: public data has no good measure of it, so it counts for a small, fixed amount. Only catchers have it. For now Game Calling is kept and shown but does not change how a game plays; the next step of the ratings overhaul gives it its work.',
    null, ['ratings/craftiness', 'ratings/framing'], []);
  rating('velocity', 'Velocity', 'Fastball speed: late swings, weak contact and strikeouts.',
    'Velocity is fastball speed in real miles per hour. It attacks the hitter\'s timing: more late swings, weaker and opposite-field contact, and strikeouts as real velocity gives them.',
    lad('Fastball speed', 'mph', [81.4, 89.8, 93.5, 97.0, 100.5]), ['ratings/command', 'ratings/arsenal'], ['stats/k-pct-pitching', 'stats/whiff']);
  rating('command', 'Command', 'How close the pitches land to the target: walks, corners, first-pitch strikes.',
    'Command is the scatter around the target: fewer walks, more corners hit and more first-pitch strikes. At the low end it brings real wildness, an occasional bad miss.',
    lad('First-pitch strike %', '%', [52.9, 57.3, 60.3, 66.5, 73.6]), ['ratings/velocity', 'ratings/tendencies'], ['stats/bb-pct-pitching', 'stats/bb-9']);
  rating('spin', 'Spin', 'How much spin a pitcher puts on the ball: more break on every pitch.',
    'Spin is a pitcher\'s spin capacity, the same on every pitch the pitcher throws: a high Spin raises the spin rate (rpm) of every pitch, and the extra spin adds break. It counts where the break takes a pitch farther from the fastball: more ride and run on a four-seamer, more drop on a curveball, more sweep on a slider. A cutter\'s or splitter\'s extra spin shows in its rpm but does not make it better. Each pitch\'s own Mastery then shapes how that pitch breaks. The pitch card shows each pitch\'s rpm and break.',
    null, ['ratings/velocity', 'ratings/arsenal'], ['ratings/movement', 'stats/whiff']);
  rating('extension', 'Extension', 'How far the pitcher reaches toward the plate before release.',
    'Extension is how far toward the plate a pitcher lets go of the ball, in feet: about 6.5 for an average big-leaguer, from under 6 to over 7. A long reach shortens the flight, so the same fastball arrives sooner and plays faster: each foot feels like about 1.7 mph more to the hitter. The pitch card shows it in feet.',
    null, ['ratings/velocity'], ['ratings/movement', 'stats/k-pct-pitching']);
  rating('craftiness', 'Craftiness', 'Sequencing: setting a hitter up with one pitch for the next.',
    'Craftiness is how well a pitcher sequences, using one pitch to set up the next so the hitter reads it late. For now Craftiness is kept and shown but does not change how a game plays; the later steps of the ratings overhaul give it its work.',
    null, ['ratings/arsenal', 'ratings/command'], ['stats/chase']);
  rating('deception', 'Deception', 'Retired in the ratings overhaul.',
    'Deception was retired in the ratings overhaul. How much a pitcher fools hitters now comes from the pitches themselves: Velocity, Spin and each pitch\'s Mastery.',
    null, ['ratings/vision', 'ratings/arsenal'], ['stats/chase', 'stats/squared-up']);
  rating('stamina', 'Stamina', 'Pitches per outing: how deep a starter goes.',
    'Stamina is how many pitches a pitcher can throw before tiring. It counts for starters and barely for relievers, so it sits outside the equal-value rule. It is on the same scale as the others: 50 is an average starter, and relievers sit at about 10–20.',
    lad('Pitches per start (real starters)', 'pitches', [17, 76, 87, 95, 100], { levels: [10, 30, 50, 70, 89] }), [], ['stats/ip', 'stats/qs']);
  rating('arsenal', 'Arsenal', 'A pitcher\'s pitches: each one\'s type, Mastery and shape.',
    'Each pitch has a Mastery (on the 1–99 scale) and a shape (a ground-ball or fly-ball tilt, a style that is neither better nor worse). Mastery is the pitch\'s own movement and polish: each point moves the pitch a little farther along its type\'s best direction (a four-seamer more ride and run; a breaking ball or change-up farther from the fastball), so it is harder to pick up and to square up. A polished pitch also repeats: no pitch breaks the same way twice, and a high Mastery keeps each throw closer to its best shape, so fewer hang. The pitch type stays the main driver and Mastery carries moderate weight. The best pitch is the put-away pitch, with a steep curve past 75. For the overall, the arsenal counts as one usage-weighted composite.',
    lad('Slider whiff % (MLB\'s)', '%', [13.7, 20.0, 33.9, 47.5, 60.2]), ['ratings/velocity', 'ratings/spin'], ['ratings/movement', 'stats/pitch-types', 'stats/whiff']);
  rating('movement', 'Movement', 'How a pitch breaks: the pitch card\'s rpm, Ride, Break and Gyro, and where they come from.',
    'Movement is not a rating of its own: it is what Velocity, Spin, Arm slot, Extension and each pitch\'s Mastery make together. Each pitch type starts from how real pitches of its type move at that speed and arm angle. Spin adds spin, and the spin adds break; the arm slot turns it (a high slot rides, a low one runs and sweeps); Mastery moves the pitch along its type\'s best direction; and each pitcher has a little shape of their own, including their own spin efficiency: how much of the spin moves the ball (a four-seamer thrown with a lot of gyro spin rides and runs less; a gyro change-up loses lift and drops). Thin air takes some away (Coors-like parks about a fifth). No pitch breaks the same way twice: each throw moves a little more or less than the pitcher\'s usual (about 2 inches either way), and the one that hangs plays like a hanger. On the pitch card, Ride is the inches a pitch rises against one with no spin, Break the inches it moves to the arm side (minus: to the glove side), Gyro the share of this pitcher\'s spin on the pitch that does not move the ball, all from the catcher\'s view on the chart. What counts for results is how far each throw moves from its type\'s average in the direction that type wants. A Stuff grade for each pitch comes in a later step.',
    null, ['ratings/spin', 'ratings/arsenal', 'ratings/extension', 'ratings/tendencies'], ['stats/pitch-types', 'stats/whiff']);
  rating('tendencies', 'Tendencies', 'Aggressiveness, swing path and arm slot: styles, not ratings.',
    'Three styles are not rated against the league and not in the overall. Each is a number from 1 to 99 with 50 in the middle, and every point counts the same: there are no tiers. Aggressiveness: a high number swings more often, in the zone and out of it and early in the count; a low number is patient. It is about even on its own, pays off with good Discipline, and free swingers tend to have less Discipline. Swing path: a high number is a lift swing, a low one a ground-ball swing; 12 points tilt a hitter\'s average launch angle about 4 degrees. Lift is slightly better on average, as for real hitters, but keeps its costs (a few more whiffs and pop-ups); it pays off most with Raw Power, and a ground-ball swing with Speed. A pitcher\'s Arm slot (a number from 1 to 99: low is a sidearm slot, high is over the top) sets the arm angle, and so how high and how far to the side the ball is released, and how the pitches move: a high slot gives a four-seamer more ride, a low one more run and sweep. The pitch card shows the slot\'s name and its angle (about 39 degrees for an average big-leaguer).',
    null, ['ratings/discipline', 'ratings/rawpower', 'ratings/command'], ['ratings/movement']);

  // ---- Stats ----
  // Counting stats (batting).
  stat('g', 'Games (G)', 'Games played in.', 'Games appeared in, as a batter or a fielder (pitchers: games pitched).', null, null);
  stat('pa', 'Plate appearances (PA)', 'Trips to the plate, every way.', 'Every trip to the plate: at-bats plus walks, hit-by-pitches and sacrifice flies. Qualifying for a rate leader takes 3.1 plate appearances a team game.', null, null, ['stats/ab']);
  stat('ab', 'At-bats (AB)', 'Plate appearances that count for batting average.', 'Plate appearances less walks, hit-by-pitches and sacrifice flies.', null, null, ['stats/pa', 'stats/avg']);
  stat('r', 'Runs (R)', 'Times scored.', 'Runs the player scored.', null, null);
  stat('h', 'Hits (H)', 'Singles, doubles, triples and home runs.', 'Times reaching base on a hit.', null, null);
  stat('2b', 'Doubles (2B)', 'Hits for two bases.', 'Hits that reached second.', null, null);
  stat('3b', 'Triples (3B)', 'Hits for three bases.', 'Hits that reached third: rare, and mostly for fast runners in big parks.', null, null);
  stat('hr', 'Home runs (HR)', 'Hits out of the park.', 'Balls hit over the fence (or, rarely, around the bases in the park).', null, null, ['stats/iso', 'stats/barrel']);
  stat('rbi', 'Runs batted in (RBI)', 'Runners who scored on the player\'s plate appearance.', 'Runs that scored because of the plate appearance (a hit, a sacrifice fly, a walk with the bases full), not on an error or a double play.', null, null);
  stat('bb', 'Walks (BB)', 'Times taking four balls.', 'Bases on balls: four pitches out of the zone, not swung at.', null, null, ['stats/bb-pct']);
  stat('k', 'Strikeouts (K)', 'Times struck out.', 'Plate appearances that ended in a third strike.', null, 'Fewer is better.', ['stats/k-pct']);
  stat('sb', 'Stolen bases (SB)', 'Bases stolen.', 'Bases taken on a steal attempt.', null, null, ['stats/cs', 'ratings/speed']);
  stat('cs', 'Caught stealing (CS)', 'Steal attempts that ended in an out.', 'Times thrown out trying to steal.', null, 'Fewer is better.', ['stats/sb']);
  // Rates (batting).
  stat('avg', 'Batting average (AVG)', 'Hits per at-bat.', 'The oldest rate in baseball: how often an at-bat ends in a hit.', 'H ÷ AB.', 'About .300 is very good; under .220 is weak.', ['stats/obp', 'stats/babip']);
  stat('obp', 'On-base percentage (OBP)', 'How often the player reaches base.', 'How often a plate appearance ends with the batter on base: hits, walks and hit-by-pitches.', '(H + BB + HBP) ÷ (AB + BB + HBP + SF).', 'About .370 is very good; under .290 is weak.', ['stats/slg', 'stats/ops', 'stats/woba']);
  stat('slg', 'Slugging percentage (SLG)', 'Total bases per at-bat.', 'How many bases the hits are worth per at-bat: a single 1, a double 2, a triple 3, a home run 4.', 'Total bases ÷ AB.', 'About .500 is very good; under .350 is weak.', ['stats/iso', 'stats/ops']);
  stat('ops', 'On-base plus slugging (OPS)', 'OBP and SLG added: a quick all-round number.', 'A quick measure of a hitter: getting on base plus hitting for power.', 'OBP + SLG.', 'About .850 is very good; under .650 is weak.', ['stats/ops-plus', 'stats/woba']);
  stat('ops-plus', 'OPS+', 'OPS against the league, with the park: 100 is average.', 'OPS scaled to the league and the home park, so seasons and parks compare: 100 is average, 120 is 20% better.', '100 × (OBP ÷ league OBP + SLG ÷ league SLG − 1), with the park factor.', '100 is average; 130 and up is excellent.', ['stats/ops', 'stats/wrc-plus']);
  stat('woba', 'Weighted on-base average (wOBA)', 'Every way of reaching base, each weighted by the runs it\'s worth.', 'Like OBP, but a walk, a single, a double and a home run each count for the runs they are worth on average this season. It is scaled to read like OBP.', 'Each event × its run weight, summed, ÷ (AB + BB + HBP + SF), scaled to the league\'s OBP.', 'About .370 is very good; under .290 is weak.', ['stats/wrc-plus', 'stats/war']);
  stat('wrc-plus', 'wRC+', 'Runs created against the league, with the park: 100 is average.', 'The runs a hitter creates (from wOBA) per plate appearance, against the league\'s average and adjusted for the park: 100 is average, 150 is 50% better.', 'From wOBA: (wOBA − league wOBA) ÷ scale + league runs per PA, against the league\'s, with the park.', '100 is average; 140 and up is a star.', ['stats/woba', 'stats/ops-plus']);
  stat('iso', 'Isolated power (ISO)', 'Extra bases per at-bat: raw power.', 'Slugging with the singles taken out: how many extra bases the hits bring.', 'SLG − AVG.', 'About .220 is a power hitter; under .110 is little power.', ['stats/slg', 'ratings/rawpower']);
  stat('babip', 'Batting average on balls in play (BABIP)', 'How often a ball put in play falls for a hit.', 'Batting average on balls in play, leaving out home runs and strikeouts. It swings with luck over a short time, but fast runners and hard hitters keep it higher.', '(H − HR) ÷ (AB − K − HR + SF).', 'About .300 is usual.', ['stats/avg']);
  stat('k-pct', 'Strikeout rate (K%)', 'Strikeouts per plate appearance.', 'The share of plate appearances that end in a strikeout.', 'K ÷ PA.', 'Lower is better for a hitter: under 15% is excellent, over 28% is high.', ['stats/k', 'ratings/contact']);
  stat('bb-pct', 'Walk rate (BB%)', 'Walks per plate appearance.', 'The share of plate appearances that end in a walk.', 'BB ÷ PA.', 'About 12% is very good; under 6% is low.', ['stats/bb', 'ratings/discipline']);
  stat('baserunning-runs', 'Baserunning runs (BsR)', 'Runs gained or lost on the bases, against an average runner.', 'Runs the player\'s baserunning adds or costs against an average runner. For now it counts steals and caught stealing (extra bases taken and double plays are not in it yet).', 'Steals and caught stealing weighted by their run values, against the league\'s rate.', '0 is average; +3 a season is very good.', ['stats/war', 'ratings/baserunning']);
  stat('war', 'Wins above replacement (WAR)', 'A player\'s whole value in one number: wins over a fill-in from the reserves.', 'How many wins the player adds over a replacement player, the kind any team can find. Hitters: batting runs from wOBA, baserunning, fielding runs measured from the plays, a position adjustment and replacement level. Pitchers: from FIP, on the runs-allowed scale. The league\'s total is about 1,000 a season.', 'FanGraphs\' method: runs above average plus position and replacement runs, ÷ the runs a win costs this season.', '2 a season is a regular, 5 an all-star, 8 and up an MVP season.', ['stats/woba', 'stats/fip', 'stats/fielding-runs']);
  // The diagnostics (DESIGN.md section 10).
  stat('pitches', 'Pitches', 'Pitches seen (or, for a pitcher, thrown).', 'The pitches in the diagnostics\' sample: the more there are, the more the percentages mean.', null, null);
  stat('squared-up', 'Squared-up %', 'Contact that got most of the swing\'s possible exit speed.', 'The share of contact (fouls included) that came off the bat at 80% or more of the most that swing could give: the barrel found. It is Barrel\'s own stat. For pitchers, against.', 'Squared-up contact ÷ all contact with a measured exit speed.', 'Higher is better for a hitter, lower for a pitcher.', ['ratings/barrel', 'stats/exit-velocity']);
  stat('strike-looking-chase', 'Strike-looking chase %', 'Swings at pitches just off the edge that look like strikes.', 'How often a batter swings at pitches just outside the zone (within a third of the zone\'s size of its edge, Savant\'s shadow band). Reading the pitch early keeps it down: Vision\'s stat.', 'Swings at shadow-band balls ÷ shadow-band balls.', 'Lower is better for a hitter, higher for a pitcher.', ['ratings/vision', 'stats/chase']);
  stat('chase', 'Chase %', 'Swings at pitches out of the zone.', 'How often a batter swings at a pitch outside the strike zone. For pitchers, how often hitters chase the pitches.', 'Swings at pitches out of the zone ÷ pitches out of the zone.', 'Lower is better for a hitter, higher for a pitcher.', ['ratings/discipline', 'ratings/vision']);
  stat('whiff', 'Whiff %', 'Swings that miss.', 'The share of swings that miss the ball entirely.', 'Misses ÷ swings.', 'Lower is better for a hitter, higher for a pitcher.', ['ratings/contact', 'ratings/arsenal']);
  stat('exit-velocity', 'Exit velocity (EV)', 'How fast the ball leaves the bat, on average.', 'The average speed of balls in play off the bat, in miles per hour.', 'Sum of exit speeds ÷ balls in play.', 'About 92 mph is very hard; under 86 is soft. Lower is better for a pitcher.', ['stats/hard-hit', 'ratings/rawpower']);
  stat('hard-hit', 'Hard-hit %', 'Balls in play at 95 mph or more.', 'The share of balls in play hit 95 mph or harder.', 'Balls in play at 95+ mph ÷ balls in play.', 'Higher is better for a hitter, lower for a pitcher.', ['stats/exit-velocity', 'stats/barrel']);
  stat('barrel', 'Barrel %', 'Balls hit hard at the best angles: the likeliest extra-base hits.', 'A barrel is a ball hit hard enough at a good enough launch angle that it usually goes for extra bases (Savant\'s definition, from 98 mph up with a range of angles that widens as it gets faster).', 'Barrels ÷ balls in play.', 'Above 10% is a slugger. Lower is better for a pitcher. (Not the Barrel rating, which is how well the bat meets the ball.)', ['stats/hard-hit', 'stats/hr', 'ratings/barrel']);
  stat('launch-angle-spread', 'Launch-angle spread (LA SD)', 'How scattered the batted balls\' launch angles are.', 'The standard deviation of the batted balls\' launch angles, in degrees. A tight band means fewer popups and topped grounders: Launch\'s stat.', 'The standard deviation of launch angle over the balls in play.', 'Lower is better.', ['ratings/launch']);
  stat('swing-decision-run-value', 'Swing-decision run value', 'Runs the swings and takes are worth, from the count.', 'Every swing and every take changes the count or ends the plate appearance; this adds up the runs those decisions were worth. Positive means good choices: Discipline\'s stat.', 'The run value of each pitch\'s result, by the count, for the batter\'s swings plus takes.', 'Higher is better for a hitter, lower for a pitcher.', ['ratings/discipline']);
  // Pitching.
  stat('gs', 'Games started (GS)', 'Games started.', 'Games as the starting pitcher.', null, null);
  stat('w', 'Wins (W)', 'Decisions won.', 'The pitcher of record when the team took the lead for good. A starter must go 5 innings to get the win (MLB\'s scoring rules).', null, null, ['stats/l']);
  stat('l', 'Losses (L)', 'Decisions lost.', 'The pitcher who gave up the run that put the other team ahead for good.', null, 'Fewer is better.', ['stats/w']);
  stat('sv', 'Saves (SV)', 'Games finished to protect a close lead.', 'A reliever finishes a win after entering with a lead of 3 runs or fewer, or with the tying run on base, at bat or on deck (MLB\'s rule).', null, null, ['stats/hld']);
  stat('hld', 'Holds (HLD)', 'Leads a reliever handed on before the end.', 'A reliever enters in a save situation, keeps the lead and leaves before the game ends. A blown save (BS) is a save chance where the reliever gave up the lead.', null, null, ['stats/sv']);
  stat('qs', 'Quality starts (QS)', 'Starts of 6 or more innings with 3 or fewer earned runs.', 'A start of at least 6 innings with no more than 3 earned runs.', null, null, ['ratings/stamina']);
  stat('ip', 'Innings pitched (IP)', 'Outs recorded, as innings.', 'Outs ÷ 3, written as innings and thirds: 6.2 means 6 innings and 2 outs. Qualifying for a rate leader takes 1 inning a team game.', null, null);
  stat('h-allowed', 'Hits allowed (H)', 'Hits off the pitcher.', 'Hits by the batters faced.', null, 'Fewer is better.');
  stat('r-allowed', 'Runs allowed (R)', 'Runs that scored on the pitcher\'s watch.', 'Every run charged to the pitcher, earned or not.', null, 'Fewer is better.', ['stats/er']);
  stat('er', 'Earned runs (ER)', 'Charged runs that weren\'t caused by errors.', 'Charged runs less those that scored because of an error.', null, 'Fewer is better.', ['stats/era']);
  stat('hr-allowed', 'Home runs allowed (HR)', 'Home runs off the pitcher.', 'Home runs hit off the pitcher.', null, 'Fewer is better.', ['stats/hr-9']);
  stat('bb-allowed', 'Walks allowed (BB)', 'Walks issued.', 'Batters walked.', null, 'Fewer is better.', ['stats/bb-9']);
  stat('k-pitching', 'Strikeouts (K)', 'Batters struck out.', 'Batters struck out.', null, null, ['stats/k-pct-pitching']);
  stat('era', 'Earned run average (ERA)', 'Earned runs per nine innings.', 'How many earned runs the pitcher allows in a nine-inning game.', '9 × ER ÷ IP.', 'Under 3.00 is excellent; over 5.00 is poor.', ['stats/era-plus', 'stats/fip']);
  stat('era-plus', 'ERA+', 'ERA against the league, with the park: 100 is average.', 'The pitcher\'s ERA against the league\'s, adjusted for the park. Higher is better: 120 means 20% better than average.', '100 × league ERA ÷ the pitcher\'s ERA, with the park factor.', '100 is average; 130 and up is excellent.', ['stats/era']);
  stat('whip', 'Walks and hits per inning (WHIP)', 'Base runners allowed per inning.', 'How many runners reach on a walk or a hit per inning.', '(BB + H) ÷ IP.', 'Under 1.10 is excellent; over 1.45 is poor.', ['stats/era']);
  stat('fip', 'Fielding-independent pitching (FIP)', 'What the ERA would be from strikeouts, walks and home runs alone.', 'The things a pitcher controls without the fielders: strikeouts, walks, hit batters and home runs, put on the ERA scale. Pitchers\' WAR is built on it.', '(13 × HR + 3 × (BB + HBP) − 2 × K) ÷ IP + a constant that makes the league\'s FIP equal its ERA.', 'Like ERA: under 3.00 is excellent.', ['stats/era', 'stats/war']);
  stat('siera', 'Skill-interactive ERA (SIERA)', 'An ERA estimate from strikeouts, walks and the kind of contact allowed.', 'Like FIP, it leaves out what the fielders and luck decide, but it uses all balls in play, not home runs: ground balls help, fly balls and popups count against, and strikeouts and grounders work together (a strikeout pitcher\'s fly balls hurt less). Ground balls, fly balls and popups are sorted by launch angle (under 10°, 25–50°, over 50°). It sits in the pitching diagnostics.', '6.145 − 16.986 × K/PA + 11.434 × BB/PA − 1.858 × net GB/PA + 7.653 × (K/PA)² ∓ 6.664 × (net GB/PA)² + 10.130 × K/PA × net GB/PA − 5.195 × BB/PA × net GB/PA, with net GB = GB − FB − PU (FanGraphs\' formula).', 'Like ERA: under 3.25 is excellent; over 4.75 is poor.', ['stats/fip', 'stats/era']);
  stat('k-pct-pitching', 'Strikeout rate (K%)', 'Strikeouts per batter faced.', 'The share of the batters faced that strike out.', 'K ÷ batters faced.', 'Above 28% is excellent; under 17% is low.', ['stats/k-bb-pct', 'ratings/velocity']);
  stat('bb-pct-pitching', 'Walk rate (BB%)', 'Walks per batter faced.', 'The share of the batters faced that walk.', 'BB ÷ batters faced.', 'Lower is better: under 6% is excellent, over 10% is wild.', ['stats/k-bb-pct', 'ratings/command']);
  stat('k-bb-pct', 'K−BB%', 'Strikeout rate less walk rate.', 'One of the best quick reads of a pitcher: strikeouts less walks, per batter faced.', 'K% − BB%.', 'Above 20% is excellent; under 8% is poor.', ['stats/k-pct-pitching', 'stats/bb-pct-pitching']);
  stat('k-9', 'Strikeouts per nine (K/9)', 'Strikeouts per nine innings.', 'Strikeouts over a nine-inning game.', '9 × K ÷ IP.', 'Above 10 is a strikeout pitcher.', ['stats/k-pct-pitching']);
  stat('bb-9', 'Walks per nine (BB/9)', 'Walks per nine innings.', 'Walks over a nine-inning game.', '9 × BB ÷ IP.', 'Lower is better: under 2.5 is excellent.', ['stats/bb-pct-pitching']);
  stat('hr-9', 'Home runs per nine (HR/9)', 'Home runs allowed per nine innings.', 'Home runs allowed over a nine-inning game.', '9 × HR ÷ IP.', 'Lower is better: under 0.9 is good.', ['stats/fip']);
  stat('babip-pitching', 'BABIP against', 'How often balls in play off the pitcher fall for hits.', 'Batting average on balls in play against the pitcher. It leans on the fielders and on luck, so a high one often comes down.', '(H − HR) ÷ (batters faced − K − HR − BB − HBP).', 'About .300 is usual; lower is better.', ['stats/babip']);
  stat('pitch-types', 'Pitch types', 'How many kinds of pitches a pitcher throws.', 'The number of pitch types in the arsenal. Starters usually throw three or more; many relievers get by on two.', null, null, ['ratings/arsenal']);
  // Fielding.
  stat('g-fielding', 'Games in the field (G)', 'Games played in the field.', 'Games played at any position in the field (DH games don\'t count).', null, null);
  stat('innings-fielded', 'Innings in the field (Inn)', 'Innings played in the field.', 'Outs recorded while the player was in the field, ÷ 3.', null, null);
  stat('po', 'Putouts (PO)', 'Outs the fielder recorded.', 'Outs made with the ball: catching a fly, tagging a runner, stepping on a base. A catcher gets one for every strikeout.', null, null);
  stat('a', 'Assists (A)', 'Throws that led to an out.', 'Throws or deflections that helped make an out someone else recorded.', null, null);
  stat('e', 'Errors (E)', 'Misplays that let a batter or runner reach or advance.', 'A fielding mistake on a ball an ordinary fielder would have handled.', null, 'Fewer is better.', ['ratings/hands', 'stats/fpct']);
  stat('fpct', 'Fielding percentage (FPCT)', 'Chances handled without an error.', 'The share of chances (putouts, assists and errors) handled cleanly. It says nothing about balls never reached.', '(PO + A) ÷ (PO + A + E).', 'Near .985 is usual; it varies by position.', ['stats/fielding-runs']);
  stat('fielding-runs', 'Fielding runs (Fld runs)', 'Runs a player\'s fielding saved against an average fielder, from the plays.', 'Each ball hit near a fielder has an expected chance of becoming an out at that position; fielding runs add up the outs made above (or below) that, as runs. They count in WAR.', 'Outs above each ball\'s expectation, by position, × the runs an out is worth.', '0 is average; +10 a season is excellent.', ['stats/war', 'ratings/range']);
  stat('framing-runs', 'Framing runs', 'Runs a catcher saved by getting borderline strikes.', 'The extra called strikes on borderline pitches a catcher caught, against an average catcher, as runs. They count in WAR.', 'Extra called strikes × the runs a ball turned to a strike is worth.', '0 is average; more is better.', ['ratings/framing', 'stats/war']);
  // The player's measures.
  stat('overall', 'Overall (Ovr)', 'One number for a player\'s value, on the ratings\' 20–99 range.', 'Each rating counted by its measured worth, as wins above replacement over a season at the player\'s position, 6 points a win. As with a rating, 50 is average, but here it is value, not one skill: about 50 is an average regular, 70 and up an all-star, 80 and up an MVP type. Relievers are on a scale of their own (the median reliever about 50, an elite closer 75–80).', null, null, ['stats/potential', 'ratings/scale']);
  stat('potential', 'Potential (Pot)', 'The overall the player could reach.', 'The scouts\' read of the best overall the player could grow to. It comes from a hidden potential, so it can be off, more for young players.', null, null, ['stats/overall']);
  stat('age', 'Age', 'The player\'s age this season.', 'Players are about 21 to 40. Young players can still grow; older ones fade (growth comes in M6).', null, null);
  // The standings.
  stat('pct', 'Winning percentage (PCT)', 'Wins per game played.', 'The share of its games a team has won. The standings are ordered by it.', 'W ÷ (W + L).', '.500 is even; .600 is a 97-win pace.', ['stats/gb', 'rules/tiebreakers']);
  stat('gb', 'Games behind (GB)', 'How far a team trails the leader.', 'The leader\'s lead over a team, in games: a win by the trailing team and a loss by the leader each close it by half a game. In the wild-card view it is counted from the third wild card, and a team inside the line shows how far ahead it is (+).', '((leader\'s W − W) + (L − leader\'s L)) ÷ 2.', 'A dash: in the lead (or on the line).', ['stats/pct']);
  stat('last-10', 'Last 10', 'The team\'s record in its last ten games.', 'Its last ten results, oldest first: a filled mark a win, an open one a loss.', null, null, ['stats/streak']);
  stat('streak', 'Streak (Strk)', 'Games won or lost in a row.', 'W3 means three wins in a row; L2 two losses.', null, null, ['stats/last-10']);
  stat('run-diff', 'Runs scored and allowed (RS, RA, Diff)', 'Runs for, runs against, and the difference.', 'RS is the runs a team has scored and RA the runs it has allowed; Diff is RS − RA. Over a season, run difference tracks a team\'s strength better than its record: about 10 runs is a win.', 'RS − RA.', 'Plus is good; +100 over a season is a contender.', ['stats/pct']);

  // ---- Rules (DESIGN.md section 5) ----
  rule('season', 'The season', '30 teams, 2 leagues of 3 divisions, 162 games each.',
    'The league has 30 teams in two leagues, the United League and the Diamond League, each with three divisions of five. Every team plays 162 games: about 52 in its division (13 against each rival), 64 against the other 10 teams in its league and 46 interleague, including its natural rival. Every game keeps full stats; full box scores are kept for your team\'s games and the last 7 days.',
    ['rules/tiebreakers', 'rules/postseason']);
  rule('tiebreakers', 'Tiebreakers and Game 163', 'A tie for a division or the last wild-card spot is played off.',
    'When the regular season ends with teams tied for a division title or the last wild-card spot, they play it off in a tiebreaker game, Game 163, which counts in the regular-season stats. Division ties come first, then the wild card. With three or more teams for one spot, they play a ladder: the top-ranked team hosts the second, and the winner hosts the third. The ranking goes by head-to-head record, then the record inside the division, then inside the league. A tie for spots every tied team gets is not played.',
    ['rules/season', 'rules/postseason']);
  rule('postseason', 'The postseason', '12 teams: 3 division winners and 3 wild cards a league.',
    'Six teams a league go on: the three division winners and three wild cards. The top two seeds in each league get a bye. The Wild Card Series is best of 3, the Division Series best of 5, the League Championship Series best of 7 and the Diamond Series best of 7. The postseason comes in M5.',
    ['rules/season', 'rules/tiebreakers']);
  rule('rosters', 'Rosters', '26 active plus about 14 reserves: 40 in all.',
    'Each team has 26 active players (13 position players, 5 starters and 8 relievers including a closer) plus a reserve squad of about 14, 40 in all. Injured players are filled from the reserves. A player sent down stays down at least 15 days for a pitcher (10 for a hitter) unless replacing an injured player. A team short of healthy players can make an emergency signing.',
    ['rules/injuries', 'rules/bullpen']);
  rule('injuries', 'Injuries and rest', 'Day-to-day knocks, the 10-, 15- and 60-day injured lists.',
    'Injuries come by a small chance in each game, a little higher for older players, catchers and pitchers with heavy workloads. Short knocks are day-to-day: the player stays on the roster and sits a few days. Longer ones go on the 10-day injured list (15 days for pitchers) or the 60-day list, and some end the season. Regulars also rest on planned days off, catchers most; there is no fatigue meter.',
    ['rules/rosters']);
  rule('bullpen', 'Bullpen rest and the shuttle', 'No reliever pitches three days in a row; worn-down relievers swap with the reserves.',
    'No reliever pitches three days in a row, and a long outing needs rest: over 20 pitches 1 day off, over 35 two, over 50 three. Starters go every fifth day. When a reliever is worn down, the team can send that reliever to the reserves and bring up a rested one: the bullpen shuttle. Those routine trips are hidden in Transactions unless you ask for them.',
    ['rules/rosters']);
  rule('positions', 'Positions', 'The infield ladder: SS, then 2B or 3B, then 1B.',
    'Each player has a main position. In the infield, a player can move only down the ladder (shortstop, then second or third, then first), never back up, at a cost of a few fielding points a step; second and third swap at the same small cost. Outfielders swap among left, center and right at a very small cost. Moves between the infield and outfield are rare and cost more. Only catchers catch, and a catcher can move to first. Anyone can DH at no cost.',
    ['ratings/range', 'ratings/arm']);

  // ---- Lookups ----
  const byName = (a, b) => a.name.toLowerCase().localeCompare(b.name.toLowerCase());
  const sorted = list.slice().sort(byName);
  function get(addr) { return by[String(addr || '').toLowerCase()] || null; }
  function shelf(name) { return sorted.filter((e) => e.shelf === name); }
  function all() { return sorted.slice(); }

  // This season's league value: from the league's totals in C (B3.stats.constants).
  const r3 = (x) => { const s = x.toFixed(3); return x < 1 ? s.replace(/^0/, '') : s; };
  const r2 = (x) => x.toFixed(2), r1 = (x) => x.toFixed(1), pc = (x) => (100 * x).toFixed(1) + '%';
  const LEAGUE = {
    avg: (b) => [r3, b.H / b.AB],
    obp: (b, p, C) => [r3, C.OBP],
    slg: (b, p, C) => [r3, C.SLG],
    ops: (b, p, C) => [r3, C.OBP + C.SLG],
    woba: (b, p, C) => [r3, C.wOBA],
    iso: (b, p, C) => [r3, C.SLG - b.H / b.AB],
    babip: (b) => [r3, (b.H - b.HR) / (b.AB - b.K - b.HR + (b.SF || 0))],
    'babip-pitching': (b) => [r3, (b.H - b.HR) / (b.AB - b.K - b.HR + (b.SF || 0))],
    'k-pct': (b) => [pc, b.K / b.PA],
    'bb-pct': (b) => [pc, b.BB / b.PA],
    'k-pct-pitching': (b, p) => [pc, p.K / p.BF],
    'bb-pct-pitching': (b, p) => [pc, p.BB / p.BF],
    'k-bb-pct': (b, p) => [pc, (p.K - p.BB) / p.BF],
    era: (b, p, C) => [r2, C.ERA],
    fip: (b, p, C) => [r2, C.FIP],
    whip: (b, p) => [r2, (p.BB + p.H) / (p.outs / 3)],
    'k-9': (b, p) => [r1, 27 * p.K / p.outs],
    'bb-9': (b, p) => [r1, 27 * p.BB / p.outs],
    'hr-9': (b, p) => [r1, 27 * p.HR / p.outs],
    'ops-plus': () => [String, 100], 'wrc-plus': () => [String, 100], 'era-plus': () => [String, 100],
    // Per team game (each team game has one starter).
    r: (b, p) => [r2, b.R / p.GS, ' runs a team game'],
    hr: (b, p) => [r2, b.HR / p.GS, ' home runs a team game'],
    k: (b, p) => [r2, b.K / p.GS, ' strikeouts a team game'],
    bb: (b, p) => [r2, b.BB / p.GS, ' walks a team game'],
    sb: (b, p) => [r2, b.SB / p.GS, ' steals a team game']
  };
  function league(addr, C) {
    const e = get(addr);
    if (!e || e.shelf !== 'stats' || !C || !C.bat || !C.pit) return null;
    const f = LEAGUE[e.id];
    if (!f) return null;
    const b = C.bat, p = C.pit;
    if (!b.PA || !p.outs || !p.GS) return null;
    const [form, v, unit] = f(b, p, C);
    if (typeof v !== 'number' || !isFinite(v)) return null;
    return form(v) + (unit || '');
  }

  B3.reference = { get: get, shelf: shelf, all: all, league: league, SHELVES: SHELVES, LADDER: LADDER };
})(typeof globalThis !== 'undefined' ? globalThis : this);
