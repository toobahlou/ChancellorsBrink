# Chancellor's Brink — Participation and Rewards

Notes from the discussion on 25 November 2026. To cross-reference with the master spec (CHANCELLORS_BRINK.md), mainly sections 9, 13, 14, 17 and 19.

## The core idea

- The whole point is to turn people into participants in research, not just viewers.
- Everyone watching the same pools sees the same match at the same moment. Finding a match is not special.
- **Sharing it is the useful act.** That is what spreads awareness, so that is what gets rewarded.
- Rewards are mostly **status**, not money. There will be very little sponsorship, so there is very little money to fight over.

## Who can be on the battlefield

**One npub = one watchtower = one node = one miner.**

| Requirement | Why |
|---|---|
| A Nostr account (npub) | Your identity, your name and picture on the field |
| A running watchtower | Does the research and signs your posts. No watchtower, no credit |
| Its own Bitcoin node | Each watchtower must run its own node. 100 accounts = 100 nodes |
| A real miner (e.g. a Bitaxe) | No miner, no soldier. A bot would need real hardware drawing real power |

How the miner is proven:

1. Point your miner at a pool with your npub as the username (as the 256 Foundation does).
2. The pool sees your shares. Shares are real proof of work and can't be faked.
3. Your watchtower confirms it, and your soldier appears.
4. If the miner stops, your soldier leaves the field.

People with a node but no miner appear as a **watchtower building** on the field, not a soldier. Their next step is to buy a Bitaxe and enlist.

## Keeping bots out

- **The hardware rule** above is the main defence.
- **Time is the reward.** New recruits serve one difficulty period (about 2 weeks) before they earn anything.
- **Rank comes from time served, not hashrate.** Splitting a big S21 into 100 npubs gives 100 fresh recruits, not veterans, and still needs 100 nodes.
- **Random spot-checks.** Ask a watchtower for details from a random old block. A real full node answers instantly. A watchtower borrowing someone else's node is slower and shows a pattern.
- **Look-alikes get flagged.** Many watchtowers giving identical answers at the same instant stand out.
- **Only real people count.** Likes, reposts and zaps only count from accounts that real Bitcoiners follow ("web of trust"). A bot farm liking itself scores zero.
- **One reward per person per finding.** No farming the same match 1,000 times.

With almost no money on offer and real hardware needed, cheating costs far more than it pays.

## What people earn

**Status (the main reward):**

- Your soldier on the field with your Nostr name and picture, seen by everyone.
- Medals that show what you did: time served, findings shared, checks done, recruits brought in.
- Gear only veterans have, e.g. Last Stand cape, Genesis helm.
- Being first: first to share a finding, or present at the first miner win.

**Two scores:**

1. **Service score (everyone equal).** Time served, findings shared and checks done. Follower count doesn't matter. This sets your rank, medals and gear.
2. **Reach score (small bonus).** Weighted by real reactions and zaps on your posts, with a cap. An influencer earns maybe 3 to 5 times more than a small account, not a million times more.

**Recruits count most.** If your post brings in someone who sets up their own watchtower and miner, that beats any reach. The new person names who brought them in when they enlist.

A small account with a node and a Bitaxe running 24/7, sharing every finding and recruiting one mate, can out-rank an influencer who posts once.

## Sharing to Nostr

1. The watchtower spots a match and writes the post, e.g. "Block X: Braiins was 99% the same as AntPool", with the footprint picture.
2. You post it to Nostr with one tap. The post links to the evidence so anyone can check it.
3. You get credit for posting it.

Note: Nostr can't count impressions (nobody tracks who saw a post). It can count likes, reposts, replies, zaps, and who they came from.

## Sponsor zaps (small bonus, if any)

- A sponsor puts sats on a battle or a big moment, like a miner win.
- Everyone with a running watchtower and miner at that moment gets a share.
- More medals means a bigger share, with a cap.

Example:

| | People | Weight each | Total weight |
|---|---|---|---|
| Recruits (no medals) | 50 | 1 | 50 |
| Veterans (4+ medals) | 10 | 5 (cap) | 50 |
| **Total** | 60 | | **100** |

A sponsor zaps 100,000 sats, so each point of weight is worth 1,000 sats. A recruit gets 1,000 sats and a veteran gets 5,000.

- The cap means veterans can't take everything.
- Medals only come from time served and real findings, so weight can't be bought.
- You must be running when it happens, which rewards loyalty.

## Open questions

- Which pools accept an npub as the username today (beyond the 256 Foundation pool)?
- How does the watchtower confirm your miner's shares: through the pool, or by watching your miner locally (DATUM)?
- What is the exact spot-check for "has its own node"?
- Which web-of-trust service or method do we use to filter real accounts?
- Medal list and the gear each one unlocks.
- Do medals ever expire, or are they kept for life? (Spec says historic medals stay; live status expires.)
