# Diamond Dash — Savant-Style Telemetry Design Decisions

This document records the locked visual system, interaction architecture, rejected alternatives, and data-handoff contracts established across the three **Diamond Dash** mockups.

---

## 1. Shared Visual System (Locked Across All 3 Files)

| Token | Value | Purpose |
| :--- | :--- | :--- |
| `--bg-page` | `#121212` | Base viewport canvas |
| `--bg-surface` | `#191B1F` | Primary player-sheet card |
| `--bg-stage` | `#14161A` | Recessed telemetry/chart stage |
| `--bg-track` / `--bg-recess` | `#23262D` | Bar tracks, segmented controls, secondary pills |
| `--text-primary` | `#EDEFF2` | Primary labels and tabular readouts |
| `--text-secondary` | `#9BA3B0` | Subtitles, units, secondary metadata |
| `--text-muted` | `#6D7584` | Eyebrows, axis ticks, quiet hints |
| `--accent` | `#8BE0F2` | **Pale ice-cyan** — strictly reserved for interactive chrome, active tabs, and selection rings |

### Core Visual Guardrails
* **Flat Matte Telemetry (No Gloss/Glow):** All pitch markers, bars, and the 3D baseball use strictly flat matte fills with `#14161A` hairline outlines. Radial specular highlights and neon glows were rejected because they clash with dark-mode data density.
* **Accent vs. Data Separation:** Pale ice-cyan (`#8BE0F2`) is never used as a data series color. Low-percentile bars use deeper slate-cobalt (`#28528C`) so cool UI chrome never reads as "poor performance."
* **Shared Pitch-Type Palette:**
  * `FF` (Four-Seam): `#E05A5A`
  * `SI` (Sinker): `#E28743`
  * `SL` / `ST` (Slider / Sweeper): `#E0A64A` / `#E0B24C`
  * `CH` (Changeup): `#4BB57D`
  * `FC` (Cutter): `#C084FC`
  * `CU` (Curveball): `#5B9BD5`
* **Typography & Accessibility:** System sans-serif stack, `font-variant-numeric: tabular-nums` right-aligned on all numeric columns, zero network requests, zero gendered pronouns ("the player", "the batter", "the pitcher").

---

## 2. Game Navigation & Progressive Disclosure

To prevent info dumps while keeping the overall scouting picture readable in one glance:
1. **Roster / Table Row:** Name, role, and 1–2 contextual numbers only.
2. **Unified Player Sheet (Overlay Drawer / Mobile Bottom Sheet):** Opens over the active game screen so closing returns the user to their exact scroll position.
   * **Tab 1 — Profile (`Mockup 1`):** Percentile bars anchored by `xwOBA`.
   * **Tab 2 — Arsenal (`Mockup 3`):** Pitch spin split, velocity, RPM, and 3D spin axis.
   * **Tab 3 — Location (`Mockup 2`):** 2D Scatter, smoothed Heat Map, and 3D Trajectory.

---

## 3. Per-Mockup Decisions & Rejected Alternatives

### Mockup 1 — Percentile Bars (`diamond-dash-mockup-1-percentiles.html`)
* **Locked:**
  * **Flush Integrated Cap:** `15px` slim bars (`18px` for the `xwOBA` hero anchor) with percentile numbers inside the right tip (auto-flipping outside when `< 14` to prevent crowding on `390px` screens).
  * **One-Eye Hierarchy:** `xwOBA` pinned at the top as the honest overall summary, followed by 3 tight clusters (`Contact Quality`, `Plate Discipline`, `Athleticism`) fitting inside a single `390×844` mobile screen.
  * **On-Demand Context:** Tapping any row expands a 1-line inline league-average comparison; flipped metrics (`K%`, `Whiff%`, `Chase%`) carry a quiet `↓` marker.
* **Rejected:**
  * *Savant circular badges with dark rings* (created a "sticker halo" on dark tracks).
  * *Grouped/Ranked sort toggle* (destroys spatial muscle memory when scouting multiple players).
  * *Synthetic 4-box summary strip* (invents fake composite averages that hide three-true-outcomes profiles).

### Mockup 2 — Pitch Location & 3D Telemetry (`diamond-dash-mockup-2-location.html`)
* **Locked:**
  * **Three-Mode Unified Stage:** `Scatter | Heat Map | 3D` sharing the exact same dark `#14161A` stage, strike zone, 3×3 grid, shadow border, and flat matte pitch dots.
  * **High-Res KDE Heat Map:** `260×260` separable Gaussian KDE with gradient-normalized anti-aliased iso-contours, always locked to the full timespan sample.
  * **Adaptive Density Control:** `30 · 100 · All` in Scatter; `1 / Type · 30 · 100` in 3D.
  * **Option A Common-Tunnel Movement (`1 / Type`):** All active pitch types launch along the same initial aim vector (calibrated so `FF` hits dead center of the zone), exposing pure velocity and Magnus movement separation.
  * **Smart 1-Tap Isolate + Multi-Compare:** Tapping a pitch when all are active isolates it in 1 tap; subsequent taps add/remove pitches for side-by-side tunneling comparison.
  * **Clamped Spherical Orbit:** Free `360°` horizontal drag, vertical elevation clamped to `+4°`–`+82°`, defaulting to `Catcher` view with `Catcher / High 3/4 / Side` presets.
* **Rejected:**
  * *Glossy 3D spheres and turf-colored field planes* (clashed with 2D telemetry aesthetic).
  * *Locking 3D to Season-only* (hid 3D during single-start scouting).

### Mockup 3 — Pitch Spin Split & 3D Spin Lab (`diamond-dash-mockup-3-spin.html`)
* **Locked:**
  * **Active vs. Inert Visual Hierarchy:** Saturated **Ride** (`#E0645C`) and **Break** (`#4EA8DE`) paired against diagonal-hatched **Gyro** (`#3A404D`) so movement efficiency reads instantly.
  * **Zero-Collision Readouts:** Percentages render inside segments `≥ 14%` and always appear in an aligned 3-column micro-readout beneath each bar.
  * **Analytical MLB Seam Geometry:** Pure-canvas 3D baseball using the exact parametric seam curve (`c = 0.22`) with 108 arc-length-uniform V-chevron stitches, pitch-specific grip orientations, and `1x / 0.25x / Pause` playback.
  * **Interactive Spin Lab:** Auto-normalizing Ride/Break/Gyro sliders (largest-remainder method), RPM slider, Backspin/Topspin toggle, and 4-Seam/2-Seam grip toggle.

---

## 4. Runtime Handoff Notes for Diamond Dash
* Every file exposes a clean top-level `DATA` object at the start of `<script>` so the game engine can drop in live player/pitch arrays without rewriting DOM or Canvas rendering logic.
* All 3D trajectories and baseball rotations are computed purely from scalar pitch telemetry (`velo`, `rpm`, `ivb`, `hb`, `relX`, `relZ`, `ext`, `plateX`, `plateZ`)—zero WebGL, zero external libraries, and zero stored frame arrays required.