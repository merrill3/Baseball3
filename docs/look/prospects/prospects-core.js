// A draft of prospect development's logic (M3's planning session (d3), Session 54): what M6 and M7 would build into
// js/core/ (the Prospects group in M6 with the growth function; the draft class and the protection rule in M7). Logic only
// (no DOM), so the farm check (farm.js) and the sample (sample.html) both run it. It uses the (d2) growth draft
// (../develop/growth.js, B3.growthDraft). Every number, name and rule here is Claude's default (notes.md explains each).
//
//   B3.prospectsDraft.RULES                 the group's cap, minor-league free agency, the protection rule's winters, the CPU's
//                                           margins, rookie limits
//   B3.prospectsDraft.CLASS                 the draft class's make-up (ages, pitchers' share, level)
//   B3.prospectsDraft.draftClass(rng, ctx, n)   n amateur players (ages 18-22), each with p.amateur = true
//   B3.prospectsDraft.setupAmateur(p, rng)  the (d2) setup with the scouts' wider error on an amateur
//   B3.prospectsDraft.walk(p, rng, share)   a young player's growth speed wanders (24 and under)
//   B3.prospectsDraft.startFarm(rng, ctx, year) a new league's Prospects group for one organization (RULES.start players,
//                                           ages 18-24, as if drafted in the last few summers)
//   B3.prospectsDraft.outlook(p)            the (d2) outlook with the young's uncertainty (the one look's numbers)
//   B3.prospectsDraft.score(p)              the scouts' ranking value (the potential, then how close he is)
//   B3.prospectsDraft.tools(p)              the scouting report: each tool now and at his peak, as the scouts see it
//   B3.prospectsDraft.eta(p, bar, year)     the season the scouts expect him to reach the bar (an overall), or null
//   B3.prospectsDraft.due(p, year)          is he in the winter he must join the 40 or be exposed (the protection rule)?
//   B3.prospectsDraft.winters(p, year)      winters left before that (0: this winter)
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const G = B3.growthDraft, RAW = G.outlook;

  const RULES = {
    cap: 30,          // the Prospects group's size an organization (MLB's farms hold about 150-200; this is the top of it)
    start: 24,        // a new league's group an organization
    mlfa: 7,          // seasons in the organization before minor-league free agency (DESIGN.md section 5, team control)
    protect: { young: 5, old: 4 },  // the protection rule: the 5th winter for a player drafted at 18 or younger, else the 4th
    margin: 3,        // the CPU brings a prospect to the 40 when he is 3+ overall points better than its weakest of his kind
    fill: 35,         // ... or to fill a hole when he is at least this good (else it signs a veteran)
    rookie: { ab: 130, ip: 50, days: 45 }  // MLB's rookie limits: a prospect is a player who hasn't passed them (and is 25 or under)
  };
  // The draft class (Claude's defaults): high-schoolers at 18, college players at 21-22, a few in between; half pitchers,
  // three in four of them starters (most pitching prospects start; many end up in the bullpen). level: the rating points
  // (against an average regular) where the average draftee's ratings are headed at his peak; each player is then generated
  // that much below it by the growth still ahead of him at his age (net of the league's yearly shift), so an 18-year-old is
  // rawer than a 22-year-old of the same promise.
  const CLASS = {
    ages: { 18: 40, 19: 6, 20: 6, 21: 34, 22: 14 },
    pitchers: 0.5, starters: 0.75,
    level: -12, spread: 3,
    err: 4,           // the scouts' error on an amateur's potential (rating points, one standard deviation; M2's is 3 at 24 and under)
    walk: 0.22        // a young player's growth speed wanders each year (x e^N(0, walk), 24 and under): prospects' stock rises and falls
  };

  const isP = (p) => p.pos === 'P';
  // The growth still ahead at an age on the curves for an average player, net of the league's shift.
  const AHEAD = {};
  function aheadAt(age, pitcher) {
    const key = age + (pitcher ? 'p' : 'h');
    if (AHEAD[key] !== undefined) return AHEAD[key];
    const groups = pitcher ? ['body', 'skill', 'skill', 'eye', 'stamina', 'skill'] : ['body', 'power', 'skill', 'skill', 'eye', 'eye', 'body', 'skill'];
    let t = 0;
    for (let a = age; a < 32; a++) {
      const m = groups.reduce((s, g) => s + G.CURVES[g][a - 18], 0) / groups.length - G.DRIFT;
      if (m <= 0) break;
      t += m;
    }
    return (AHEAD[key] = t);
  }

  function amateur(rng, ctx, age, extra) {
    const pitcher = rng.chance(CLASS.pitchers);
    const level = CLASS.level - aheadAt(age, pitcher) + rng.normal(0, CLASS.spread) + (extra || 0);
    const p = pitcher ? B3.players.pitcher(rng, ctx, { role: rng.chance(CLASS.starters) ? 'SP' : 'MR', tier: 'regular', level: level, age: age })
      : B3.players.hitter(rng, ctx, { pos: B3.data.LINEUP_POS[rng.int(8)], tier: 'regular', level: level, age: age });
    p.amateur = true;
    return p;
  }
  // An amateur's hidden development numbers: the (d2) setup, then the scouts' wider error at the draft.
  function setupAmateur(p, rng) {
    G.setup(p, rng);
    p.dev.err = Math.round(rng.normal(0, CLASS.err) * 10) / 10;
    return p.dev;
  }
  // A young player's development speed wanders (a share of a year): no one, the scouts included, knows how a 19-year-old
  // turns out; the outlook follows the wander, so his potential moves month to month (his stock).
  function walk(p, rng, share) {
    if (p.age > 24 || !p.dev) return;
    p.dev.grow = Math.round(Math.max(0.2, Math.min(3, p.dev.grow * Math.exp(rng.normal(0, CLASS.walk) * Math.sqrt(share)))) * 100) / 100;
  }
  function ageFrom(rng, table) {
    const ks = Object.keys(table);
    return +ks[rng.weighted(ks.map((k) => table[k]))];
  }
  function draftClass(rng, ctx, n) {
    const out = [];
    for (let i = 0; i < n; i++) out.push(amateur(rng, ctx, ageFrom(rng, CLASS.ages)));
    return out;
  }
  // A new league's group: players drafted 0-4 summers ago (ages 18-24), a little thinned at the top as if the best had
  // already come up; their home record says when and how old they were drafted.
  function startFarm(rng, ctx, year) {
    const out = [];
    for (let i = 0; i < RULES.start; i++) {
      const ago = rng.int(5), age0 = ageFrom(rng, CLASS.ages), age = Math.min(24, age0 + ago);
      const p = amateur(rng, ctx, age, ago >= 3 ? -2 : 0);
      delete p.amateur;
      p.home = { round: 1 + rng.int(10), year: year - ago, age: age0 };
      out.push(p);
    }
    return out;
  }

  // The one look's numbers for the young (the (d2) outlook, made honest for prospects): a young player's road is uncertain
  // (the scouts' error, the wander, busts), so the scouts' potential is shrunk toward a fringe big-leaguer (SHRINK.to) by
  // age, the way a careful scout regresses a raw kid's tools; the range widens below 23 (the (d2) table: ±6 at 22 and under).
  // farm.js checks it: potential bands reach about what they say.
  const SHRINK = { to: 40, k: { 18: 0.7, 19: 0.7, 20: 0.72, 21: 0.75, 22: 0.8, 23: 0.88, 24: 0.94 } };
  const RANGE = { 18: 8, 19: 8, 20: 7, 21: 7, 22: 6, 23: 5, 24: 5, 25: 3, 26: 3 };
  function outlook(p) {
    const o = Object.assign({}, RAW(p)), k = SHRINK.k[p.age] || 1;
    if (p.age <= 24) o.phase = 'rising';
    if (o.phase === 'rising') {
      const pot = Math.round(o.potential > SHRINK.to ? SHRINK.to + (o.potential - SHRINK.to) * k : o.potential);
      const r = RANGE[p.age] || 0;
      o.potential = Math.max(o.now, pot);
      o.low = Math.max(o.now, o.potential - r); o.high = Math.min(99, o.potential + r);
      // Still young: rising, even when the careful read leaves little room (a long shot, not a player at his peak).
    }
    return o;
  }
  // The scouts' ranking value: the potential they read, and a little for how good he is now, so of two with the same
  // ceiling the nearer ranks higher.
  function score(p) {
    const o = outlook(p);
    return o.potential + 0.2 * o.now;
  }

  // The scouting report: each tool now and at his peak (the growth he is expected to have, as the scouts read his growth
  // speed, net of the league's shift: what he would be in today's league). Hitters: Hit (Contact, Timing), Power (Raw Power,
  // Launch), Eye (Recognition, Discipline), Run (Speed, Baserunning), Glove (Range, Hands; Framing for a catcher), Arm.
  // Pitchers: Velocity, each pitch, Command, Deception, Stamina (starters).
  const TOOLS = {
    hitter: [['Hit', ['contact', 'timing']], ['Power', ['rawPower', 'launch']], ['Eye', ['recognition', 'discipline']],
      ['Run', ['speed', 'baserunning']], ['Glove', ['range', 'hands']], ['Arm', ['arm']]],
    pitcher: [['Velocity', ['velocity']], ['Command', ['command']], ['Deception', ['deception']], ['Stamina', ['stamina']]]
  };
  function seenAhead(p) {
    // The scouts' growth speed (his true one with their error, as the (d2) outlook reads it), the expected change of every
    // rating to his peak, net of the league's shift.
    const d = p.dev, save = d.grow;
    d.grow = Math.max(0.2, d.grow * (1 + (d.err || 0) / Math.max(4, G.riseAhead(p) * d.grow + 4)));
    const out = {};
    for (const k of G.keys(p)) {
      let t = 0;
      for (let a = p.age; a < 32; a++) {
        const g = k[0] === '@' ? 'skill' : G.GROUP[k], base = G.CURVES[g][Math.min(27, a - 18)];
        if (base <= 0) break;
        t += base * d.grow * ((d.mix && d.mix[g]) || 1) - G.DRIFT;
      }
      out[k] = Math.max(0, t);
    }
    d.grow = save;
    return out;
  }
  function tools(p) {
    const ahead = seenAhead(p), get = (k) => (k[0] === '@' ? p.arsenal[k.slice(1)].grade : p.ratings[k]);
    const one = (name, ks) => {
      ks = ks.filter((k) => get(k) !== undefined && G.keys(p).indexOf(k) >= 0);
      if (p.pos === 'C' && name === 'Glove') ks = ks.concat(['framing']);
      if (!ks.length) return null;
      const now = ks.reduce((s, k) => s + get(k), 0) / ks.length, fut = ks.reduce((s, k) => s + Math.min(99, get(k) + (ahead[k] || 0)), 0) / ks.length;
      return { name: name, now: Math.round(now), future: Math.round(fut) };
    };
    const list = [];
    if (!isP(p)) for (const [n, ks] of TOOLS.hitter) list.push(one(n, ks));
    else {
      list.push(one('Velocity', ['velocity']));
      for (const t of p.pitches) list.push(one(t, ['@' + t]));
      list.push(one('Command', ['command']), one('Deception', ['deception']));
      if (p.role === 'SP') list.push(one('Stamina', ['stamina']));
    }
    return list.filter(Boolean);
  }

  // The season the scouts expect him to reach an overall of `bar` (the league's typical last man of his kind on a 26): his
  // expected overall year by year on the curves at the scouts' speed, net of the league's shift.
  function eta(p, bar, year) {
    const o = outlook(p);
    if (o.now >= bar) return year;
    if (o.potential < bar) return null;
    // A straight line from now to the potential by his peak (about 27) is close to the curves' path for the young.
    const years = Math.max(1, 27 - p.age), step = (o.potential - o.now) / years;
    for (let y = 1; y <= years; y++) if (o.now + step * y >= bar) return year + y;
    return year + years;
  }

  function winters(p, year) {
    if (!p.home || p.home.year === undefined) return null;
    const need = p.home.age <= 18 ? RULES.protect.young : RULES.protect.old;
    return need - (year - p.home.year + 1);
  }
  function due(p, year) { const w = winters(p, year); return w !== null && w <= 0; }

  // One look everywhere (DESIGN.md section 9): the draft replaces (d2)'s outlook with this one, so the Development page, the
  // Prospects page and every player page read the same numbers.
  G.outlook = outlook;

  B3.prospectsDraft = { RULES: RULES, CLASS: CLASS, outlook: outlook, SHRINK: SHRINK, RANGE: RANGE, draftClass: draftClass, setupAmateur: setupAmateur, walk: walk, startFarm: startFarm, score: score, tools: tools, eta: eta,
    due: due, winters: winters, aheadAt: aheadAt };
})(typeof globalThis !== 'undefined' ? globalThis : this);
