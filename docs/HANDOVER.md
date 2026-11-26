# Handover: state of the game, 26 Nov 2026

> **26 Nov 2026: direction changed to an information map. See INFO_MAP_BRIEF.md. This file describes the current 3D prototype, which is parked.**

## What the game is

A 3D battlefield of Bitcoin block-building.
- **Miners** (orange coats) choose their own transactions: OCEAN with DATUM, solo pools (CKPool, Public Pool), and miner-declared Stratum V2.
- **Hashers** (blue coats with their pool's colour band) let a pool choose for them. Big pools count as hashers even when they build their own templates.
- The message: centralisation wins every day. Groundhog Day. The war is only won when templates stop being handed down from the top.

## What's built (site/index.html, about 215 KB, three.js r128, no server)

- **Hex map.** 144 hexes, one per block. Each block takes a hex. A pool's first block becomes its base, placed by how closely its template matches pools already on the map. A close match starts beside that pool; a poor match starts far out. Lightning hits the hex just taken.
- **Ground battle.** The camera opens on the ground. Named players (demo) with Nostr-style name tags stand on their side's hexes and shoot across borders. Tap a player for a profile card (Node / Miner / DATUM / Nostr chips, days served, reports shared, recruits, gear, service record).
- **Map button.** Switches between the ground battle and the whole-day hex map.
- **Flags | Templates toggle.** Flags colours by finder. Templates recolours hexes by template family, with a wave and a "N flags · M templates" headline. With demo data it barely changes. Needs real data.
- **Tap a hex.** Opens that block with a simple merkle tree drawing next to the closest-matching pool's tree.
- **End of day.** "Day N. Lost again." with a losing streak, then a day report in Stats: template builders, builders needed for half the blocks, % copies, per-pool bars, a similarity grid, the closest pairs, a ready-to-post line. Then the board wipes.
- **Wall of past days.** Mini maps of recent days. Tap one for its report.
- **Watch mode** hides the interface for viewing.

## How the code is laid out (search these names)

- Field and terrain: `Hgt()`, `paintV()`, maps `MAPS`, craters `freshCrater`.
- Block flow: `landBlock()` → `hexAdd()` → `battleStep()`; end of day in the code after `BT.blocks>=DAY`; new day `newBattle()` / `hxReset()`.
- Hex map: `HXS` (per hex: key, pool, height, family), `HXK` (owner per hex), `HXST` (each pool's first hex), `hxPlace()` (where a block lands), `hxPaint()`, `hxLabels()`.
- Templates: `fprint()` (DEMO fingerprints), `fsim()`, `FPROWS`, `famOf()`, `setTView()`.
- Fighters: `FT`, `ftSync()` (who stands where), `ftStep()` (move and shoot), `soldier()`, `openCard()` (profile).
- Reports: `dayRep()`, `reportHTML()`, `heatSVG()`, `wallHTML()`, `fillPanel()`.
- Camera: `orbit`, `setView()`, `camHome()`, `director()`.

## Demo data (must never be posted)

`POOLS` + `pick()` (block finders by share), `fprint()` (fingerprints), `simBattle()` (past days), `MINERS` / `HASHERS` (players). The collector replaces these. See COLLECTOR_BRIEF.md.

## Known problems

- The toggle shows almost nothing on demo data.
- The fighting is thin. Early in the day the sides are far apart, so it's pot shots.
- Soldiers are code-built shapes. Todd wants the concept-art look: proper free-licence 3D models.
- Tapping a player zooms in very close and the card covers them.
- On phones the map edges are cut off. The past-days wall is desktop only.
- A boxed-in pool's next hex jumps to the nearest free one, leaving split patches.
- Leftover code from older versions (old trench battalions, landmarks) is hidden, not removed.

## Open design questions (Todd to decide)

1. **Battle format.** Keep the 144-block day, use a rolling map of the last 144 blocks, or difficulty periods (2,016 blocks) as campaigns.
2. **War meter.** "Builders needed to make half the blocks" or "miners' share of blocks".
3. **Miners' movement.** Todd described miners starting at a bunker with a flag, off the grid, pushing out towards the pools' hexes while the hashers run in from off the map to each new hex; being surrounded and forced back. Not built. Questions asked: what a miner-built block does, whether pools fight each other, and when the miners count as defeated.
4. **Payout layer.** Agreed in principle: vault marks for pool-held pay, gold rims for blocks that paid miners directly. Not built.
5. **Alliances.** Same-template families as supply lines; same-wallet (TrustPool → ViaBTC) as an "unmasking". Not built.
6. **Solo block moment.** A rare, full win: slow motion, a fort that lasts the campaign, the finder's name if they opt in. Not built.

## Suggested next steps

1. Collector in Docker (COLLECTOR_BRIEF.md). Nothing else matters until the data is real.
2. Feed real families into the toggle, then record a real clip for Todd.
3. Payout layer and the ladder ranks.
4. Miners' bunker and hashers running in (after Todd answers question 3).
5. Free 3D model packs for soldiers and vehicles.

## Testing tools (tools/)

These were used in the chat's Linux sandbox. They will need paths changed.
- `screenshot_test.py`: loads the game in headless Chrome (Playwright), runs it forward, and takes start/end/card screenshots. Usage: `python screenshot_test.py 1440 810 tag`.
- `debug_eval.py`: loads a debug copy of the game that exposes `window.EV` and runs JavaScript in the page, then takes a screenshot.
- `record_clip.py`: records frames of the toggle. Make a GIF or MP4 with ffmpeg.
- `example_patch.py`: how changes were made. Each version was a Python script of exact find-and-replace edits on the previous version. A git repo is better from here on.
- For tests, make the debug copy by inserting `window.EV=function(s){return eval(s);};` before `var last=performance.now();`.

## Links

- Live preview (Claude artifact, Todd only): https://claude.ai/artifact/EhYNZBsSXCd2hZaYA64aa5
- Earlier full write-up: "The Front — Everything So Far" (Claude doc): https://claude.ai/artifact/MLcq9CQyqe1kb9x4367ydc
