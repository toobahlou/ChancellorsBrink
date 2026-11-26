# Who gets paid? Coinbase check, 26 Nov 2026

Source: mempool.space pool block lists, about 50 recent blocks per pool, plus one OCEAN block opened in full. A sample, not every block. The pattern held in every block seen.

## Results

| Pool | Coinbase payout | Meaning |
|---|---|---|
| Foundry, ViaBTC, MARA, SpiderPool, Braiins, Poolin | 1 fixed address, every block | Pool holds the money |
| AntPool, F2Pool, Luxor, SECPOOL, Binance Pool, CloverPool | 2 fixed addresses, every block | Pool holds the money |
| TrustPool | Same address as ViaBTC (1PuJjnF476W3…) | Different name, same wallet |
| Solo CK | Finder's own address, plus one fixed small address (likely CKPool's fee) | Finder paid by the block |
| Public Pool | A different single address each block; several tagged "Public Pool on Umbrel" | Finder paid; often self-hosted |
| OCEAN | 16–48 addresses per block. Block 977437: 17 paid outputs, about 20% to one address that appears first in every OCEAN block (likely OCEAN's own) | About 80% paid to miners in the block |

## Last month (4,443 blocks, mempool.space)

- Pool chooses and pool pays: about 95%.
- OCEAN (mostly miner-chosen, mostly paid in the block): 175 blocks, about 4%.
- Solo (choose and get paid by the block): 8 blocks, about 0.2%.
- No operator at all (P2Pool v2): 0. Not live yet.
- DMND (Stratum V2): no blocks.

## Notes

- CloverPool's tags still say "btccom". It's the old BTC.com, which the 2024 b10c study found on AntPool's template.
- AntPool's "friends" share its template but have their own payout addresses. Template sharing and wallet sharing are separate things.
- An address doesn't prove who owns it. We rely on how each pool says it pays.
- Only one OCEAN block was opened in full, so the 80/20 split may vary.

## The ladder (used for player ranks and the war meter)

- Rung 0, Hasher: pool chooses, pool pays.
- Rung 1, Builder: miner chooses, pool pays.
- Rung 2, Sovereign: miner chooses, block pays the miner.
- Rung 3, Free: no operator (P2Pool v2). Locked for now.
