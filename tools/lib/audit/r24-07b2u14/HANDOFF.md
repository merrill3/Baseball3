# Hand-off from 7b2u14 (Dec 30, 2026): stopped before round 2 by the brief's rule (the hand's aim can't be reached). Report: `state.md` 678. No candidate season played; both rounds left; seeds 683 to 686 NOT played
**Done:** plan; the nine old checksums back (`out/prove.txt`); base seasons `c4`, `who` on 675 to 682; the hand check (`hand678.py`, `out/hand-c4.txt`).
**Written, never run:** `fit678.py` (round 2's fit as `plan.md` says). It still holds the hand's aim (`dhand`): take that out, or add the ruled lever to the patch and the emulator first.
**Left:** the ruling; the fit; play and read (`round676.sh` calls `fit676.py` and saves in its own folder: call `play670.sh` and the readers from here instead); the read's added lines (tries by plate appearance split by kind; how a chance is counted).
**Set up a new machine:** `../r24-07b2u13/HANDOFF.md`, steps 1 to 3 (play the base seasons on `/root/w/r676c`; about 15 minutes, beside the downloads).
**Trap:** `prep()` fails on chances the emulator has already run on: `c.attrs.clear()` first.
