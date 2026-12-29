# Step 7b2g10: the bat ahead of square, measured; the lag and the sliding ball tried. Told and got (report: `state.md` 655)
Paper only. No seasons, no candidate, nothing in `js/`.

**The data.** The OpenBiomechanics Project, Driveline Baseball (`github.com/drivelineresearch/openbiomechanics`, commit `331af0d1`, release `dataset-v1`), CC BY-NC-SA 4.0 with its one more exclusion (nobody employed by, tied to or a large shareholder of a professional sports organization or a financial analysis firm). `LICENSE-DATA.md` read whole first: it says what the brief says. The data stays outside the repository (`/root/obp`); only scripts and small tables of many hitters together are here.
**How it was got.** Its downloader was refused (it wants a signed-in `gh`; the GitHub API answers 403 for this repository here). The repository itself was read by plain `git clone` of a public repository, which this session's own tool offered. The release's files answered an ordinary public link with no sign-in: `hitting_c3d.zip`, `hitting_joint_angles.zip`, `hitting_landmarks.zip`; all three match the project's own checksums.

**Seen before anything was told:** the repository's documents (pitching machine, about 65 mph from about 40 ft; 677 swings, 98 hitters: 517 college, 83 high school, 47 minor league, 30 independent; exit speed's middle 91), the marker files' layout, the first row of its tables. No lead, no bat angle.
**Why the raw markers:** the finished tables pass everything through a 20 per second smoothing, which mixes the frames after contact into it, and hold no bat axis. The point-of-interest table is used as a check on speed and climb.

## Told before part 1 is read (Dec 29, 2026)
**The reader.** On a made-up rigid bat with a planted lead, with markers' noise of 1 mm and a jolt at contact: the lead back within .3 degrees on average, 1 a swing (8 in 10). 🚩 **A trap named first:** the markers sit on the bat's skin, so the line through them can be 1 to 3 degrees off the bat's own middle line. It turns with the bat's roll, so it blurs between hitters more than it shifts the average (7 in 10); read with the markers' own skin fit out, and without, beside each other.
1. The lead's mean +1 to +5 (7 in 10), its sd 3 to 5; between hitters larger than within one (7 in 10). Along the bat +1 to +6 mph.
2. It grows inside and shrinks out front (6 in 10): 0 to -2 for 10 in more in front, +1 to +4 a foot inside.
3. It hardly moves with bat speed, under 1.5 degrees for 10 mph (6 in 10).
4. Frame by frame it falls into contact, by .2 to .8 degrees a thousandth (5 in 10): the hands slow and curl in.
5. The bat's own angle against the plane of the last 40 thousandths: within 2 degrees on average, sd 2 to 4 (6 in 10).
6. Climb rises .5 to 1.2 degrees a thousandth into contact, pointing turns 1.5 to 2.2 to the pull side (8 in 10).
**Part 2.** Bat speed's middle 66 to 70 on the sweet spot, 3 to 5 under MLB's; climb within 3 of MLB's; hang 28 to 34 (7 in 10).
