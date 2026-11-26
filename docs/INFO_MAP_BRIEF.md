# Brief: the information map (new direction, 26 Nov 2026)

## The decision

Chancellor's Brink becomes an **information map**, not a game. The information should talk.
People should be able to see from the data alone that it's a war, without soldiers to tell them.

Model: Andrej Karpathy's **usaciv** (https://karpathy.ai/usaciv/, MIT licence, source zip linked from its "?" help). A calm, honest, explorable map of real data with lenses. Our difference: our data is live, every block.

Keep the MIT licence notice and credit usaciv if we fork its code. Credit stratum.work and b10c for methods.

## The board

- **The last 144 blocks** as hexes, one hex per block. (A 2,016-block difficulty period can come later as a second board.)
- A pool's first block is its base, placed by how closely its template matches pools already on the board. A close match sits beside that pool; a poor match starts far out. Each later block grows the pool's own ground. (Already built in `site/index.html`: `hxPlace()`.)
- Tap a hex for that block: the three answers (who chose, who got paid, who's really behind it) and the merkle tree next to the closest-matching pool's.

## Lenses (recolour the whole board, one at a time)

Each lens carries a name, a plain-English definition, its rule, its source and an always-visible caveat.

1. **Flags**: who found the block.
2. **Templates**: who really chose the transactions. Pools on the same template share a colour. Rule: 10 or more of 12 merkle branches identical, from jobs seen in the same block interval.
3. **Payout**: who got paid. The pool's own wallet (vault mark) vs miners paid directly in the block (gold rim).
4. Later: Ladder rung, Fees, Empty blocks, Time between blocks.

Toggling between Flags and Templates ("12 flags · 4 templates") is the key moment. It should look great as a 10-second clip.

## Top bar (yields)

Block height, the difficulty countdown, network hashrate, the miners' share of blocks today, and "builders needed to make half the blocks". Each one is clickable for a short explanation and a leaderboard.

## Panels

- **Pool View:** blocks found, template family, payout style, ladder rung, whether miners can build their own templates there, and disputes shown next to the data.
- **Day report:** already built (`reportHTML()`): builders, half-the-blocks count, % copies, similarity grid, closest pairs, a post line.
- **The war:** a meter of blocks by ladder rung over months, plus the wall of past days (mini boards). The Groundhog Day message lives here.
- **Sources (Almanac):** every number, where it came from, when it was fetched, and its rule.
- **Contributors:** npubs whose watchtowers sent job data, and who shared which findings.

## Rules (from usaciv)

1. Missing data is unknown, never 0.
2. Every rule is published in plain text and quoted in the interface.
3. Every view carries its caveat.
4. A data check runs before anything goes live. Any failure means no publish. Demo numbers can never reach the public page.
5. The web address saves the exact view (lens, hex, pool), so links open what you saw.
6. Share: a link, a PNG, and a short clip made in the browser.

## Participation (unchanged purpose: people help with the research)

- One npub = one watchtower = one node = one miner.
- Watchtowers send pool job data to the collector. That's the research.
- Credit, not gear: contributors are listed by npub, and each shared finding carries the sharer's name.
- No monetary rewards. Avoid bots: real hardware is required.

## Parked

- 3D soldiers, vehicles and battlefield (the code stays in git history; it may return later as a zoom-in "battle view").
- The world map (nodes, hashrate by country, treasuries, ETFs, Lightning). Much later, if at all.

## Build order

1. Collector (COLLECTOR_BRIEF.md). Nothing goes public on demo data.
2. Fork usaciv's renderer, lens system, legend, tooltips, URL state, share and Almanac. Swap its US grid for our 144-hex board.
3. Port our hex placement, block card, merkle tree and day report into it.
4. Lenses 1 to 3, then the top bar, then Pool View, then the war panel.
5. The share clip.

## Status, 26 Nov 2026 (parked)

`site/index.html` now opens as the info map (version front43): a top bar of figures, four lenses (Flags, Templates, Copies, Payout) that recolour the board in a wave, a legend with counts, rule, source and caveat, pool name plates, hover details per block, and click for the merkle tree. Todd: "This is beautiful… the lenses work great", but there's a very long way to go. Screenshot: `docs/lenses-v1.png`. Parked here until the collector brings real data.
