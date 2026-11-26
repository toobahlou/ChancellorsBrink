# Decisions Todd has made

Newest first within each topic. Ask Todd before reversing any of these.

## Latest direction (26 Nov 2026), which overrides older items below

- **It's an information map, not a game.** The information should talk. People should see it's a war from the data, without characters. See INFO_MAP_BRIEF.md.
- **Info first, with lenses**, in the style of Karpathy's usaciv.
- The world view (nodes, countries, treasuries) is a far later part, if at all.
- 3D soldiers and the battlefield are parked.

## Purpose

- The aim is education. The game exists to turn people into participants in the research, not just viewers.
- The war is won when block templates are no longer handed down from the top. No single battle wins it.
- The message is that centralisation wins every day: Groundhog Day, losing over and over.
- The game concept can be redesigned to suit the education material.
- Motto: "Freedom is never more than one generation away from extinction." Ronald Reagan, 1961.

## Sides and data

- Miners: OCEAN with DATUM, CKPool, Public Pool, solo, miner-declared Stratum V2 (DMND). Everyone else is a hasher, including big pools that build their own templates (Foundry, F2Pool, ViaBTC).
- Assign sides pool by pool from template analysis. Almost no correlation with AntPool & friends is the miners' side.
- Keep the name "AntPool & friends" for the shared-template group.
- Public data only. stratum.work is fine to use, with credit.
- Show disputes next to the data (for example Braiins disputing that it proxies AntPool).
- Show who got paid (the coinbase), not just who chose the transactions.
- Colours: agnostic to orange and blue.

## The map

- Hexes, one per block.
- No fixed bases. A pool's first block is its base, placed by template match. A close match spawns next to that pool; a poor match starts out towards the trenches. Never random.
- Lightning hits the hex just taken.
- No front line down the middle. No field landmark labels.
- A Flags | Templates toggle: Flags by finder, Templates by who really chose.
- The hex map is a layer. The main view must show players and a battle worth screenshotting.

## Players and rewards

- One npub = one watchtower = one node = one miner (for example a Bitaxe). A node with no miner shows as a watchtower building.
- Avoid bots at all costs. Being on the field needs real hardware.
- Rewards are status: badges, medals, gear, visibility. No monetary worth.
- Sponsorship will be very small. Any zaps are shared out with more weight for more medals. Sponsors need Todd's approval. Lucky zaps are undecided, so leave them out for now.
- Every watchtower sees the same findings, so the reward goes to the person who shares a finding to Nostr. Recruits count most. Don't make it useless for people with no followers.
- Name tags show the Nostr name and picture, like dash.256f.org.

## Look and feel

- 3D, Foxhole / Anvil Empires-style battlefield (Siege Camp). Loves the concept art's soldiers and vehicles; ignore its fake stats.
- Short shareable GIFs and clips are a sharing format, for example of the toggle. Only from real data.
- Minimal server. All rendering in the player's browser.

## Rules

- Never post or spread demo numbers.
- No Star Wars references. No copyright or trademark breaches.
- Don't use real people's names without opt-in.
- Plain English, short, answer first.
