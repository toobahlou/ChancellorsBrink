# Chancellor's Brink (working name, was "The Front")

A 3D browser game that shows who really builds Bitcoin's blocks.
The aim is education, and turning viewers into people who help with the research.

Owner: Todd. Handed over from a Claude chat on 26 Nov 2026 to carry on in BUZZ.

## Run the game

    docker compose up -d --build

Open http://localhost:8090. Stop with `docker compose down`.
The game is one file: `site/index.html`. three.js r128 is in `site/vendor/` (no internet needed).

Everything in the game is DEMO DATA today. Never post its numbers anywhere.

## Read these, in this order

0. `docs/INFO_MAP_BRIEF.md`: **the current direction.** An information map, not a game. It overrides older plans.
1. `docs/HANDOVER.md`: what exists, how the code works, what's broken.
2. `docs/DECISIONS.md`: every decision Todd has made. Don't re-open these without asking him.
3. `docs/COLLECTOR_BRIEF.md`: the next job. Real data.
4. `docs/findings/`: the research so far.

## Working with Todd

- Todd is dyslexic. Write short, plain English. Answer first, then detail.
- Don't hedge, and don't lecture. Say what you did and what's next.
- Show, don't describe: screenshots and short clips beat paragraphs.
- No Star Wars references. No real people's names unless they opt in. No copyrighted art.
