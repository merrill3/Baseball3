# The audit's full fetch and reduce: the runbook (Phase 1 packet A4)

Written Dec 11, 2026 (packet A4, part 1). This is the one long download of the ratings overhaul: every regular-season pitch of 2024, 2025 and 2026 from Baseball Savant, plus the leaderboards. It runs **outside a chat** (it takes hours of mostly waiting). A chat then does part 2: it commits the four manifests and the brief. Every choice here is Claude's default unless marked otherwise.

## What it makes

| Set | What | Requests | Raw (estimate) | Kept |
|---|---|---|---|---|
| `sc2024`, `sc2025`, `sc2026` | every pitch, one Statcast search a day, Mar 15 to Oct 5 | 205 a season | about 3 MB a game day, about 600 MB a season | the cache: `pitches-YYYY-MM.tsv.gz` + `manifest.json`, about 165 bytes a pitch, about 120 MB a season |
| `lb` | `realdata.js`'s leaderboards plus arm angles, active spin and swing path | about 100 | a few MB | the raw files (later packets read them) |
| `mlbapi` (optional) | MLB Stats API players with debut dates (H3 needs them) | 3 | a few MB | the raw files |
| `smoke` | a trial: A2's three days and one leaderboard of each kind | 36 | about 10 MB | both |

FanGraphs (`fg`) is left out: A2 found it behind a Cloudflare challenge.

**Time** (an estimate, not measured): Savant answers a day's search in roughly 5–30 s, and the loop waits 3 s between requests, so a season takes about 30–120 minutes. The reduce takes a few minutes a season.

**What is committed** (part 2): only `tools/lib/audit/manifest-sc2024.json`, `-sc2025.json`, `-sc2026.json`, `-lb.json` and `docs/overhaul/briefs/A4-fetch.md`. The manifests hold counts, column names, blanks and SHA-256 hashes: no names, no IDs, no per-player rows. The raw files and the cache are never committed.

## Choose a route

1. **GitHub Actions** (`.github/workflows/audit-fetch.yml`; nothing runs on your computer, no chat usage). GitHub shows a manual workflow's Run button only once the file is on the default branch (it is); the run itself can use any branch's version of the file (pick it in the Run box, or `gh workflow run audit-fetch.yml --ref BRANCH`). Each set is a few clicks; the last run, `publish`, puts the cache in the public Release `audit-cache-v1`, where chat sessions download it.
2. **Your computer** (Mac or Linux; on Windows, Git Bash or WSL): Node 18 or newer, `curl` and about 3 GB free. You keep the cache yourself.
3. **A background cloud session**: only if its network allows `baseballsavant.mlb.com` (and `statsapi.mlb.com` for `mlbapi`). The Dec 10 session reached Savant; the Dec 11 session was refused (HTTP 403, its network settings). Allowed hosts are set on claude.ai under Settings → Capabilities. The session's files last up to 30 days.

Whichever you choose, run `smoke` first: if its three days come back and reduce, the rest will.

## Route 1: GitHub Actions

1. Actions tab → **Audit fetch** → **Run workflow**. Pick the branch (`main`, or the branch with the version you want), the set, and how many days GitHub keeps the artifact (default 14; up to 90).
2. Run `smoke`. When it's green, open the run: the summary lists the days, pitches and any failed files. Then run `sc2024`, `sc2025`, `sc2026` and `lb` (and `mlbapi` if you like), one at a time (a second run waits for the first).
3. A red run means some files failed after 4 retries; the summary names them. The artifact is still uploaded. Re-run that set (it fetches everything again; each run starts empty).
4. Each run's artifact is `audit-<set>-<run id>`: the cache (or the raw files in `raw-<set>/`), `manifest-<set>.json`, `failed.txt`, `summary.txt` and `urls.tsv`.

5. **Publish** (the last step). Run the workflow once more with set **`publish`** and **`run_ids`** = the run IDs of the green season runs, one per set, separated by spaces (for example `111 222 333 444 555` for sc2024, sc2025, sc2026, lb, mlbapi; up to 6). It downloads those runs' artifacts, merges them into one cache (as "Putting the Actions artifacts into one cache" below does by hand: the month files, hash-checked; one `manifest.json`; each set's `manifest-<set>.json`), adds the `lb` and `mlbapi` raw files beside them, and uploads all of it as the assets of the Release named in the **`tag`** input (default **`audit-cache-v2`** since R2.3a; made on the first publish into that tag; public; not marked "latest"). The publish refuses **`audit-cache-v1`**, uploading nothing, unless the **`overwrite_v1`** box is ticked (default off), so v1 can't be replaced by mistake. Each publish **replaces every asset** of its release: a set left out of `run_ids` is removed from the release. `RELEASE.json` and the release notes list the sets, their runs and their failed files. It stops, uploading nothing, on a set given twice, a month in two sets, two different raw files of one name, or a month file whose hash differs from its manifest. It has its own concurrency group, so it never cancels a fetch waiting its turn.

**Getting the cache** (from the release):
- **A chat or packet session:** `gh release download` does not work there (it uses GitHub's GraphQL API, which sessions refuse, checked Dec 11), and artifacts can't be downloaded either (their storage host, `*.blob.core.windows.net`, is refused). The release's files can, through the REST API and plain downloads:

```
CACHE=~/b3-audit/cache; mkdir -p $CACHE
gh api repos/merrill3/baseball3/releases/tags/audit-cache-v1 --jq '.assets[].browser_download_url' | (cd $CACHE && xargs -n1 -P4 curl -sS -fL -O)
node -e 'require("./tools/lib/audit/cache").each(process.argv[1], () => {}, { verify: true, cols: ["game_pk"] }).then((n) => console.log(n + " rows, hashes ok"))' $CACHE
```

  (Only the cache, without the raw files: `--jq '.assets[] | select(.name | test("^(pitches-|manifest|RELEASE)")) | .browser_download_url'`.)
- **Your computer:** `gh release download audit-cache-v1 --repo merrill3/baseball3 --dir ~/b3-audit/cache`, or the release's page under Releases.
- The raw files sit in the same folder as the cache; a packet that reads them takes that folder as its raw folder too. The artifacts themselves stay downloadable from each run's page (Artifacts, at the bottom) or with `gh run download <run id> --repo merrill3/baseball3 --dir <folder>` on a computer, for as long as their retention lasts.

**Who can see them:** the repo is public, so **anyone can download the release** (it stays until it is deleted; owner's choice, Dec 11), and any signed-in GitHub user can download the artifacts while GitHub keeps them. They hold Savant's own pitch data with Savant's numeric player IDs (the cache) and, for `lb`, the leaderboards as fetched, names included. All of it is public on Savant already. To take it down, delete the release (and its tag) on GitHub.

**What the workflow can't do:** commit, push or change the code. The fetch job's token is read-only (`permissions: contents: read`) and checkout keeps no credentials; the publish job's token can write releases (`contents: write`, `actions: read`) and it checks nothing out.

## Route 2: your computer (or a cloud session)

From the repo's folder, with two folders outside the repo:

```
RAW=~/b3-audit/raw; CACHE=~/b3-audit/cache; mkdir -p $RAW $CACHE
good() {  # an HTTP success, not an HTML error page (unless the source is a page); a Statcast day's header names game_pk
  local h; [ -s "$2" ] || return 0; case "$1" in *.html) return 0 ;; esac
  h=$(head -c 4096 "$2"); [[ "$h" =~ ^[[:space:]]*\< ]] && return 1
  case "$(basename "$1")" in sc_*) [[ "$h" == *game_pk* ]] || return 1 ;; esac; return 0
}
fetch() {  # one set, 3 s apart, up to 4 retries; skips files already fetched, so it can be re-run after a stop
  node tools/audit.js urls --set=$1 --dir=$RAW | while IFS=$'\t' read -r f u; do
    [ -e "$f" ] && continue
    for a in 0 1 2 3 4; do
      [ $a -gt 0 ] && sleep $((15 * a))
      curl -sS -f -L -A Mozilla/5.0 --max-time 600 -o "$f.part" "$u" && good "$f" "$f.part" && mv "$f.part" "$f" && break
    done
    [ -e "$f" ] || { rm -f "$f.part"; echo "FAILED $(basename "$f")"; }
    sleep 3
  done
}
fetch smoke                                   # the trial
node tools/audit.js reduce $RAW /tmp/b3-smoke-cache  # 3 days; should print about 13,000 pitches
fetch sc2024; fetch sc2025; fetch sc2026; fetch lb; fetch mlbapi
node tools/audit.js reduce $RAW $CACHE --years=2024
node tools/audit.js reduce $RAW $CACHE --years=2025
node tools/audit.js reduce $RAW $CACHE --years=2026
# the per-season manifests that part 2 commits
for s in 2024 2025 2026; do node -e '
  const m = require(process.argv[1]), y = process.argv[2], k = (o) => Object.fromEntries(Object.entries(o).filter(([d]) => d.startsWith(y)));
  require("fs").writeFileSync(process.argv[3], JSON.stringify(Object.assign({}, m, { months: k(m.months), days: k(m.days) }), null, 1) + "\n");
' $CACHE/manifest.json $s $CACHE/manifest-sc$s.json; done
```

Notes:
- **Reduce each season in one run** (as above), never a month at a time: the pitcher's pitch count carries across days only within a run (A3's caveat). Re-running a season replaces its months in the manifest.
- A file that failed prints `FAILED`; run the same `fetch` again and only the missing files are fetched. An empty Statcast day (no games) is a short file and is fine.
- In a cloud session, run the fetch in the background (it outlasts a reply) and keep `RAW` and `CACHE` in the session's scratch folder.
- `manifest-lb.json` on this route (the workflow makes it for you): put the leaderboard files in a folder of their own and hash them, as the workflow does:

```
mkdir -p ~/b3-audit/lb && node tools/audit.js urls --set=lb --dir=$RAW | cut -f1 | while read -r f; do [ -e "$f" ] && cp "$f" ~/b3-audit/lb/; done
node -e '
  const fs = require("fs"), path = require("path"), crypto = require("crypto"), [dir, out] = process.argv.slice(1), files = {};
  for (const f of fs.readdirSync(dir).sort()) { const b = fs.readFileSync(path.join(dir, f)); files[f] = { bytes: b.length, sha256: crypto.createHash("sha256").update(b).digest("hex") }; }
  const commit = require("child_process").execSync("git rev-parse --short HEAD").toString().trim();
  fs.writeFileSync(out, JSON.stringify({ schema: "b3-raw/1", set: "lb", built: new Date().toISOString().slice(0, 10), code: { commit }, files }, null, 1) + "\n");
' ~/b3-audit/lb $CACHE/manifest-lb.json
```

## Putting the Actions artifacts into one cache

Later packets read one folder (`--cache=$CACHE`). Download the season artifacts (each lands in a folder of its own name), move their month files and season manifests into `$CACHE` (the months don't overlap), then merge the manifests into one `manifest.json`:

```
for s in sc2024 sc2025 sc2026; do mv DOWNLOADS/audit-$s-*/pitches-*.tsv.gz DOWNLOADS/audit-$s-*/manifest-$s.json $CACHE/; done
node -e '
  const fs = require("fs"), path = require("path"), [dir, ...sets] = process.argv.slice(1);
  const ms = sets.map((s) => JSON.parse(fs.readFileSync(path.join(dir, "manifest-" + s + ".json"), "utf8")));
  const cols = JSON.stringify(ms[0].columns);
  if (ms.some((m) => JSON.stringify(m.columns) !== cols)) throw new Error("the seasons were reduced with different columns");
  const out = Object.assign({}, ms[0], { months: {}, days: {}, code: { commits: [...new Set(ms.map((m) => m.code.commit))], reducer: ms[0].code.reducer } });
  for (const m of ms) { Object.assign(out.months, m.months); Object.assign(out.days, m.days); }
  out.months = Object.fromEntries(Object.entries(out.months).sort()); out.days = Object.fromEntries(Object.entries(out.days).sort());
  fs.writeFileSync(path.join(dir, "manifest.json"), JSON.stringify(out, null, 1) + "\n");
  console.log(Object.keys(out.months).length + " months, " + Object.keys(out.days).length + " days");
' $CACHE sc2024 sc2025 sc2026
```

(`DOWNLOADS` is where the artifacts were unzipped. Leave each artifact's own `manifest.json`, `failed.txt` and `summary.txt` behind.)

## The checks (part 2 runs them; you can too)

**1. Days and pitches per season.** Accept: about 185–195 non-empty days and about 700,000–730,000 pitches each.

```
node -e '
  const m = require(process.argv[1]);
  for (const y of ["2024", "2025", "2026"]) {
    const d = Object.entries(m.days).filter(([k]) => k.startsWith(y)).map(([, v]) => v);
    console.log(y, "days", d.length, "non-empty", d.filter((x) => x.rows > 0).length, "pitches", d.reduce((s, x) => s + x.rows, 0),
      "dropped", d.reduce((s, x) => s + x.dropped, 0));
  }
' $CACHE/manifest.json
```

**2. The hashes.** Every month file against the manifest (it also reads every row):

```
node -e 'require("./tools/lib/audit/cache").each(process.argv[1], () => {}, { verify: true, cols: ["game_pk"] }).then((n) => console.log(n + " rows, hashes ok"))' $CACHE
```

**3. The attack days.** The 12 days `real.attack` was built from (`tools/lib/real.js`, Session 30) must give its zone shares within 0.1 point (bunts and unlocated pitches left out, as A3's report and `attackOnly` count them):

```
node -e '
  const real = require("./tools/lib/real").attack, days = new Set(real.days), z = {}; let n = 0;
  require("./tools/lib/audit/cache").each(process.argv[1], (r) => {
    if (days.has(r.game_date) && r.zone && !r.bunt) { z[r.zone] = (z[r.zone] || 0) + 1; n++; }
  }, { years: [2024, 2025], cols: ["game_date", "zone", "bunt"] }).then(() => {
    let bad = 0;
    for (const k of ["heart", "shadowIn", "shadowOut", "chase", "waste"]) {
      const s = Math.round(1000 * (z[k] || 0) / n) / 10, d = Math.round(10 * (s - real.zones[k].share)) / 10;
      if (Math.abs(d) > 0.1) bad++;
      console.log(k.padEnd(10), s, "real", real.zones[k].share, "diff", d, Math.abs(d) > 0.1 ? "MISS" : "ok");
    }
    console.log(n + " located pitches on the 12 days (real.attack: " + real.pitches + " pitches)" + (bad ? "; STOP: " + bad + " zones off" : ""));
  });
' $CACHE
```

`real.attack` stores shares to 0.1 point, so a 0.1 difference can be rounding alone; a difference over 0.1 is a stop (write it in the brief).

## Where the cache lives

**The Release `audit-cache-v1`** in merrill3/baseball3 (owner's choice, Dec 11: a public release that stays until deleted). Later packets (B1 onward) need it each time they run, in the session that runs them: a packet session downloads it first with the REST line under "Getting the cache" above (about 120 MB a season). The season runs' artifacts are the source it was published from; A4's brief records their run IDs. On route 2, the folder you kept is the master copy; to share it with sessions, upload its files to the release by hand (`gh release upload audit-cache-v1 FILES --clobber` on your computer).

## Part 2 (a chat, after the runs)

On route 1, give the chat the five run IDs; it publishes them (step 5, if not done yet) and downloads the release itself. On route 2, give it the four manifests (`manifest-sc2024.json`, `-sc2025.json`, `-sc2026.json`, `-lb.json`), the output of the three checks above, the summaries (failed files, if any), and where the cache lives. The chat copies the manifests to `tools/lib/audit/`, writes `docs/overhaul/briefs/A4-fetch.md` (the plan's section 8.2 template: days and pitches per season against the accept ranges, the attack-day table, bytes per pitch, failed or missing days, the cache's location, the route used and its run time), runs `node tools/audit.js check` and `node tools/test.js`, and commits. A season outside the accept ranges, a hash mismatch or an attack-day miss is a stop (the packets' stop rule): the brief says what was found, nothing else is changed.

## v2 (R2.3): `hit_distance_sc`, published as `audit-cache-v2`

R2.3a added `hit_distance_sc` (Statcast's distance of a ball in play, in feet) to the cache's columns, after `hc_y`, for R2.3c's flight refit (`docs/overhaul/phase2-r23.md`). The reducer's columns come from `sources.js`, so only the three Statcast sets need fetching again; the `lb` and `mlbapi` sets haven't changed, and v1's artifacts of them stay on GitHub until **2027-03-11**. **`audit-cache-v1` stays as it is**: v2 is a second release beside it, and the publish refuses v1's tag unless `overwrite_v1` is ticked.

1. **Three season runs**, from the branch that has R2.3a (`claude/optimistic-rubin-5osy34` once it is merged), one after another (the concurrency group queues them; about 40 minutes each):

```
for s in sc2024 sc2025 sc2026; do
  gh api -X POST repos/merrill3/baseball3/actions/workflows/audit-fetch.yml/dispatches \
    -f ref=claude/optimistic-rubin-5osy34 -f "inputs[set]=$s" -f "inputs[retention_days]=90"
done
gh api 'repos/merrill3/baseball3/actions/workflows/audit-fetch.yml/runs?per_page=5' --jq '.workflow_runs[] | [.id, .status, .conclusion, .display_title] | @tsv'
```

   Each run's `manifest-<set>.json` lists `hit_distance_sc` among its `columns` (blank on every pitch that isn't a ball in play).
2. **Publish**, when all three are green: set **`publish`**, **`run_ids`** = the three new run IDs plus v1's `lb` run **48702765865** and `mlbapi` run **48704224420** (five in all), **`tag`** = **`audit-cache-v2`** (the default), `overwrite_v1` left off:

```
gh api -X POST repos/merrill3/baseball3/actions/workflows/audit-fetch.yml/dispatches -f ref=claude/optimistic-rubin-5osy34 \
  -f "inputs[set]=publish" -f "inputs[retention_days]=14" -f "inputs[run_ids]=SC2024 SC2025 SC2026 48702765865 48704224420" -f "inputs[tag]=audit-cache-v2"
```

   The merge stops if the three seasons were reduced with different columns (all three must come from R2.3a's code).
3. **Getting v2:** as "Getting the cache" above, with `audit-cache-v2` in place of `audit-cache-v1`. `node tools/replay.js --cache=$CACHE` needs v2: on a v1 cache it stops with "needs audit-cache-v2". The packets that ran on v1 (B1 to X4, the ladders) read the same columns from v2, so either release serves them.

## v3 (Dec 19, 2026): seasons 2021–2023, published as `audit-cache-v3`

Earlier seasons for year-to-year reads (aging, a pitcher's seam effect repeating, M6's growth curves), **not** calibration targets: 2023 brought the shift ban, the pitch clock and bigger bases, so the engine's targets stay 2024–26 (Claude's default, `state.md` 392). 2020 (60 games) is left out. Same columns as v2; Savant's 2021 day file was checked to carry every column the reducer requires (`state.md` 392).

1. **Three season runs**, from `claude/optimistic-rubin-5osy34` (pick it in "Use workflow from"): Actions → **Audit fetch** → Run workflow, set **sc2021**, then **sc2022**, then **sc2023** (the concurrency group queues them; about 40 minutes each; no chat usage).
2. **Publish:** set **publish**, run_ids = the three runs' IDs, tag **`audit-cache-v3`**. v1 and v2 stay as they are.
3. **Using it:** download it into its own folder (the REST line in "Getting the cache", with the tag `audit-cache-v3`), e.g. `~/b3-audit/cache-v3`, and read it beside v2.
