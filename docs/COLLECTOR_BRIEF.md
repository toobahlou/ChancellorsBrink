# Collector brief: real data for the game

## Why

The game's key view is the **Flags | Templates** toggle. Flags colours each block by the pool that found it. Templates colours it by whoever really chose the transactions. With demo data the toggle shows almost nothing. Only real job data can show the truth, whatever it is.

## What to collect, at every block

Three questions per block. All of it is public data.

1. **Who chose the transactions?** Each pool's current mining job (`mining.notify`) has merkle branches. Pools sending the same branches, in the same order, at the same moment, are mining the same template.
2. **Who got paid?** The coinbase outputs of the block (addresses and amounts).
3. **Who is really behind it?** Shared templates (from 1) and shared payout addresses (from 2), for example TrustPool pays ViaBTC's address.

## How

- **Jobs:** base it on stratum.work's open-source collector, github.com/bboerst/stratum-work. It connects to each pool's stratum port like a miner and records every `mining.notify`. Credit stratum.work clearly in the game. Todd knows its maker.
  - Store per pool: time seen, prevhash (identifies the height), the merkle branches, coinbase part hashes, job id.
  - Some pools need a login. Use the endpoints and approach stratum.work uses. Read each pool's terms.
- **Blocks:** Todd's own node (best) or the mempool.space API. Per block: height, hash, time, coinbase tag (scriptSig as text), and every coinbase output (address, sats).
- **Pool names:** mempool.space's pool tags (github.com/mempool/mining-pools) to name blocks.

## Matching rule (start here, tune with real data)

- Same template = 10 or more of the first 12 branches identical, from jobs seen in the same block interval.
- Similar is not the same. Every honest pool picks the same top-fee transactions, so the first branch or two often match between independent pools. That's normal. Only near-full matches mean a shared source.
- Group pools into "template families" fresh at every block. Families can change from block to block.

## Output for the game (data contract)

Serve JSON the game can poll, for example `GET /api/blocks?since=<height>`:

    {
      "height": 977437,
      "hash": "0000…607b",
      "time": 1764120000,
      "pool": "OCEAN",                 // finder, from tags
      "tag": "OCEAN.XYZ … Pow.re",     // readable coinbase text
      "payout": [ { "addr": "bc1q2824…", "sats": 62977494 }, … ],
      "jobs": [ { "pool": "AntPool", "branches": ["…", "…"], "seen": 1764119990 }, … ],
      "family": ["AntPool", "Binance Pool", "Poolin"],  // pools on the finder's template, empty if none
      "miner_built": true              // DATUM miner tag, solo pool, or a miner-declared SV2 job
    }

Plus `GET /api/summary?days=30` for the war meter: blocks per rung, blocks per family, builders needed to make half the blocks.

## Where the game reads it

In `site/index.html` these are demo and must be swapped for the feed:
- `POOLS` and `pick()`: random block finders. Replace with real blocks in order.
- `fprint()` and `FPROWS`: fake merkle fingerprints. Replace with real job branches.
- `famOf()`: groups pools into template families. Keep the logic and feed it real branches.
- `seedBattles()` and `simBattle()`: simulated past days. Replace with real history.
- `MINERS` and `HASHERS`: invented players. Later, real npubs via watchtowers.

## Done means

- The collector runs in Docker next to the game, on Todd's machine.
- The toggle shows real families for the last 144 blocks.
- A 10-second clip of the toggle, from real data, that Todd is happy to post.
