# POD256 episode 133: notes for the game

"Bitcoin Mining Without Gatekeepers: Inside P2Pool v2, Hash Hijacking and Open Firmware". Read from the episode's published transcript (auto-generated).

- **Payout matters as much as templates.** Whoever controls the coinbase controls payment. Even when miners build templates, the pool can still refuse to pay. This is why the game shows "who got paid" as well as "who chose".
- **Stratum V2 is not automatically miner-built.** MARA mines Stratum V2 blocks with its own templates, but MARA is both the miner and the pool. Only miner-declared jobs count as miner-built.
- **Luxor hijack.** A bug in Luxor's miner-management software let someone switch many miners' pool and payout address. The hosts say about 13 EH/s went to an OCEAN payout address for a couple of hours. Lesson: a spike of OCEAN blocks isn't proof of a miners' surge.
- **256 pool gamification.** Badges, loyalty multipliers (reset after a week away), and naming machines and identities with Nostr. Very close to our participant design. Worth talking to them.
- **Other notes.** P2Pool v2 mainnet is not before next summer. Canaan has open firmware for the Nano 3S. HydraPool publishes share data through an endpoint.
