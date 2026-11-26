# Chancellor's Brink: Step 1 Findings

**What can we classify today, and does the battle work on real blocks?**
25 November 2026. Desk research plus a replay of the game's own battle rules on real pool shares. For `docs/research/` in the repo.

## Update: public data only (same day)

**This changes point 1 below.** We can classify miner-built blocks from public chain data, with no help from pools.

**OCEAN DATUM blocks show it on chain.** DATUM Gateway writes the coinbase as:

`height · pool tag · 0x0F · gateway owner's own tag · 0x00 · unique ID`

(see `datum_coinbaser.c`). On OCEAN that reads `< OCEAN.XYZ >`, then `0x0F`, then the miner's tag. The three blocks reported as DATUM (944635, 944643, 944644) all have this format: Simple Mining, Data Factory and ZettaPOW.

A sample of 74 recent OCEAN blocks (mempool.space, heights 975,229 to 977,437):

| Gateway tag | Blocks | Share | Reading |
|---|---|---|---|
| A named miner or host (SoV, Pow.re, Peak Mining, SixThirtyAI, Sympatheia, Print Crypto and 7 others) | 60 | 81% | **Miner-built:** their own gateway and node |
| NiceHash | 8 | 11% | Built by NiceHash's gateway. People renting hash there don't choose. **Count as unknown or pool-built** |
| `00OCL1` to `00OCL4` | 6 | 8% | Probably OCEAN's own gateways for normal miners, so **pool-built**. Confirm with OCEAN |

- **OCEAN's public API** (`api.ocean.xyz/v1/blocks`) has a `legacy` field. It was `false` on every recent block, which suggests all OCEAN blocks now go through DATUM gateways. Its meaning isn't documented on a page we could reach. The coinbase tag is the better signal.
- **Result:** about 2.5% of all blocks are miner-built (81% of OCEAN's 3.1%). It's about 2.9% if NiceHash counts.
- **Worth showing in the game:** three operators (SoV, Pow.re, Peak Mining) built 54% of the OCEAN sample. Even the decentralised side has its big players.

**Public Pool** (GitHub `benjamin-wilson/public-pool`, GPL-3.0):

- It asks its own Bitcoin node for the template (`getblocktemplate` on `BITCOIN_RPC_URL`). It writes the tag `Public-Pool` unless the operator sets `POOL_IDENTIFIER`.
- **Self-hosted** (Umbrel, Start9, your own box): the template comes from **your** node, so it's **miner-built**.
- **Hosted** (web.public-pool.io): the template comes from **their** node, so it's **pool-built** for the miner. Payouts still go straight to the miner's address.
- On chain, both say `Public-Pool` unless someone changes the tag. **We can't tell them apart from the chain alone.** Mark as unknown, or match against the hosted site's own list of found blocks.
- Self-hosted instances only report shares to web.public-pool.io if `EXTERNAL_SHARE_SUBMISSION_ENABLED=true`. It's off by default.

**CKPool** (GitHub mirror `ckolivas/ckpool`, GPL-3.0, last commit 24 Nov 2026):

- Builds the template from **its own** Bitcoin node: IPC on Bitcoin Core 32 multiprocess, or `getblocktemplate` as a fallback.
- Always writes `ckpool` into the coinbase, then the operator's own signature (`btcsig`, up to 38 characters).
- **solo.ckpool.org** (mempool's "Solo CK"): **their** node, so **pool-built.** The miner gets the whole reward, but doesn't choose the transactions.
- **Self-hosted ckpool** (the solo install script, and Apollo-style kits): **your** node, so **miner-built.**
- On chain: `ckpool` plus a known hosted pool's signature means pool-built. `ckpool` with no signature, or an unknown one, means probably self-hosted, so **likely miner-built** (mark as likely, not proven).

**Updated replay at 2.55% miner-built:**

- **Current rules:** still 0 wins.
- **Daily-target rule:** about 3.7 miner-built blocks a day on average.

| Win the day if miners build at least | 5 | 6 | 7 | 8 |
|---|---|---|---|---|
| Days won | 31% | 16% | 7.5% | 3% |

A target of 7 gives roughly one win every two weeks. That's rare enough to matter, but still real.

## The short answer

1. **Very few blocks can be proven miner-built today.** Best case is about 1 to 3 in every 100 blocks. Most of that is OCEAN blocks built with DATUM, and we can't yet tell which OCEAN blocks those are.
2. **Under the current game rules, the miners can never win.** Not even if 35% of blocks were miner-built. They only start winning at about 50%. The battle is rigged, and the spec's critics would be right.
3. **Every battle lasts about one day (131 to 150 blocks), and almost every one gets the same rank.** The rank tiers don't mean anything on real data.
4. **Who takes the flag depends on how we group pools.** The prototype's "AntPool & friends" group is wider than the evidence supports.
5. **The collector we need already exists as open source** (stratum.work). We can learn from it and credit it.

## 1. What counts as miner-built

| Source | Who builds the template | Can we prove it from the chain? | Blocks in last 3 months |
|---|---|---|---|
| Big pools (Foundry, AntPool, F2Pool and others) | The pool | Yes. Pool named in the coinbase | Most of 13,512 |
| OCEAN, pool template | OCEAN | Pool is named. Template origin is not visible on chain | Part of 423 |
| OCEAN with DATUM | **The miner** | Not from the chain alone. OCEAN's own site marks DATUM blocks | Part of 423 (split unknown) |
| DMND with Stratum V2 Job Declaration | **The miner** | Only via DMND or the miner saying so | First ever block: 955,318, on 25 June 2026 |
| Solo pools (Solo CK, Braiins Solo) | **The pool** (the miner takes its template) | Pool named | 8 |
| Home solo kit running its own node (e.g. FutureBit Apollo) | **The miner** | Named in the coinbase | 1 |
| Unknown | Unknown | No | 31 |

Notes:

- **Solo is not the same as miner-built.** On a solo pool like CKPool, the pool still builds the template. It only counts as miner-built if the miner runs their own node, for example a self-hosted solo setup or an Apollo.
- **OCEAN's pool template is still pool-built.** This applies even though OCEAN is the decentralisation-minded pool. Only its DATUM blocks are miner-built.
- **Biggest unknown:** what share of OCEAN's blocks are DATUM blocks. A July 2025 report counted 173 DATUM blocks since launch. DATUM grew a lot in 2026 (hosted miners, BIP110 signalling). OCEAN's dashboard shows the split, but it couldn't be fetched from here. **Action:** get this from OCEAN directly, or record it from their site daily.

**Real 3-month pool shares** (mempool.space, 13,512 blocks): Foundry 25.4%, AntPool 20.1%, F2Pool 16.1%. The top 4 pools built 70.5% of blocks. OCEAN 3.1%, unknown 0.2%.

## 2. What the 2024 template study found

0xB10C compared pool templates from June to September 2024 by matching Merkle branches.

- **Pools sharing a template (80 to 99% similar):**
    - AntPool, Poolin and BTC.com
    - SecPool and SigmaPool
    - Braiins and Ultimus
    - SpiderPool and Binance Pool. Binance switched to the AntPool template in August 2024.
- **Only sometimes linked:** Braiins proxied Foundry about 10% of the time. Luxor proxied SBICrypto about 2%.
- **Braiins and AntPool were only about 32% similar.** That's low.
- **Independent:** F2Pool, Foundry (apart from Braiins sometimes copying it) and ViaBTC.
- **Normal level for unrelated nodes:** about 1% (OCEAN's own template vs CKPool solo).
- **The author's caution:** the study is preliminary, and it doesn't prove one company runs the linked pools.

**What this means for the game:**

- **The prototype puts SECPOOL, Braiins and Luxor in "AntPool & friends".** The 2024 study doesn't back that.
- **Our example post, "Braiins was 99% the same as AntPool", is not supported by this study.** It found 32%. We must not use that line until our own collector shows it.
- **This data is two years old.** Pools change, so our own collector has to establish the current picture.

## 3. Replay: the game's current rules on real data

**The rules as coded:**

- The line moves 2/132 per block in the first third, 1/132 in the middle and 0.667/132 in the last third.
- A pool-built block moves it forward. A miner-built block moves it back.
- **Loss:** the line reaches the end, 100%. **Win:** the miners push it back to −40%.

**The test:** 20,000 battles per scenario, drawn at random from the real 3-month shares. Unknown blocks don't move the line.

| Scenario | Miner-built share | Battle length (median) | Miners win | Ranks |
|---|---|---|---|---|
| A. Only proven home solo | 0.01% | 131 blocks (~0.9 days) | 0% | 100% Fighting retreat |
| B. A quarter of OCEAN is DATUM | 0.79% | 133 | 0% | 100% Fighting retreat |
| C. Half of OCEAN is DATUM | 1.57% | 135 | 0% | 100% Fighting retreat |
| D. All of OCEAN counted | 3.14% | 139 | 0% | 97% Fighting retreat, 3% Hard-fought |
| E. Prototype demo shares | 4.84% | 145 | 0% | 74% Fighting retreat, 26% Hard-fought |

**Where wins start:** 35% miner-built gives 0%, 45% gives 0.4%, and 50% gives 70%.

**Who takes the flag** (scenario C):

| Grouping | Flag winner |
|---|---|
| Prototype "AntPool & friends" (AntPool + SECPOOL + Braiins + CloverPool + Poolin + Luxor) | AntPool group 82%, Foundry 18% |
| Only the 2024-linked pools (AntPool + Poolin + Binance) | Foundry 74%, AntPool group 24% |

**What's broken:**

- **The miners can't win** unless they build half of all blocks. That's not a battle, it's a scripted loss.
- **Battles always last about a day.** "Rout" never happens, and "Last stand" and "Hard-fought" almost never do, so the ranks tell viewers nothing.
- **The flag winner is decided by our grouping choice,** not by evidence.

## 4. A fairer rule to test next

**One battle = 144 blocks (about one day). The miners win the day if they build at least a set number of blocks.** The set number is fixed at launch, from real data.

How often miners would win, by target:

| Miner-built share | Win if ≥ 3 | Win if ≥ 4 | Win if ≥ 5 | Win if ≥ 6 |
|---|---|---|---|---|
| 0.79% (B) | 10.5% of days | 2.6% | 0.5% | 0.1% |
| 1.57% (C) | 39% | 19% | 7.6% | 2.5% |
| 3.14% (D) | 83% | 66% | 47% | 29% |

Why this is better:

- **Wins are rare but real,** so they're worth celebrating.
- **If more miners build their own templates, wins come more often.** The game honestly shows progress.
- **If adoption drops, wins dry up.** The game honestly shows that too.
- **The line can still move block by block within the day,** so the drama stays.

**Catch:** the right target depends on the real DATUM share (B, C or D give very different results). Set it only after we have real numbers.

## 5. The collector already exists

- **stratum.work** is open source: github.com/bboerst/stratum-work. It connects to pools, listens for their mining jobs and shows Merkle branches 0 to 12, the coinbase and timings live.
- **Built from:** Python/Flask, RabbitMQ, a Kubernetes collector (one pod per pool) and MongoDB.
- **Licence:** not stated on the page. **Check with the author before reusing any code.** You already know him, so ask and credit him, as planned.
- **Our version:** a single small Docker collector, a few pools, storing to local files or SQLite. Simpler than his setup, and right for an office server.

## Next steps

1. **Ask OCEAN, or record from their site, which blocks are DATUM.** This sets the real miner-built share.
2. **Ask stratum.work's author** about licence, reuse and credit.
3. **Build our Docker collector** (Step 2) on your office server. Start with Foundry, AntPool, F2Pool, ViaBTC, SpiderPool, Braiins, SECPOOL, Luxor and OCEAN.
4. **Fix the prototype now, cheaply:**
    - Narrow "AntPool & friends" to what evidence supports, or mark it "under review".
    - Remove the "Braiins 99% AntPool" example.
    - Switch to the daily-target win rule, labelled "early data".
5. **After 2 to 4 weeks of collecting,** set the win target and the pool groups from our own data.

## Sources

- [0xB10C, Block template similarities between mining pools (Sept 2024)](https://b10c.me/observations/12-template-similarity/)
- [mempool.space, 3-month pool block counts (API, fetched 25 Nov 2026)](https://mempool.space/api/v1/mining/pools/3m)
- [DMND, first Stratum V2 Job Declaration block](https://blog.dmnd.work/dmnd-mines-the-first-known-bitcoin-block-using-stratum-v2-job-declaration/)
- [OCEAN, The Origins of DATUM](https://ocean.xyz/datum)
- [Publish0x, OCEAN mines 10 DATUM blocks in a day (173 DATUM blocks to date)](https://www.publish0x.com/blockchain-development/ocean-pool-mines-10-bitcoin-blocks-in-a-day-xeoygme)
- [D-Central, Stratum V2 deployment tracker](https://d-central.tech/stratum-v2-deployment-tracker/)
- [stratum.work](https://stratum.work/) and [source](https://github.com/bboerst/stratum-work). Author says fine to use, with credit
- [mempool.space, recent OCEAN blocks with coinbase tags](https://mempool.space/api/v1/mining/pool/ocean/blocks) and [blocks around 944,644](https://mempool.space/api/v1/blocks/944644)
- [OCEAN public API, blocks](https://api.ocean.xyz/v1/blocks)
- [DATUM Gateway source (`src/datum_coinbaser.c`)](https://github.com/OCEAN-xyz/datum_gateway)
- [Public Pool source](https://github.com/benjamin-wilson/public-pool)
- [CKPool source mirror](https://github.com/ckolivas/ckpool)
- Replay script: `research/replay.py` (attached)
