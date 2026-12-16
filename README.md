# Every Retry a Fresh Charge

[![make.fun · u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![rank](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/Fauziwildan0856/makefun-load-bearing-v2-20261216/rank.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![reward](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/Fauziwildan0856/makefun-load-bearing-v2-20261216/reward.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)

An entry for make.fun's "Load-Bearing Excuse: The One-Line Contest" bounty, $2 in USDC.

## The excuse

> I left the X-Replay-Key header in the gateway; 612 jobs now reuse it as their idempotency key, so removing it makes every retry a fresh charge.

A temporary replay header quietly became the deduplication key for 612 jobs. Pull it out now and every harmless retry turns into a brand-new charge — the workaround is load-bearing, and production is standing on it.

## How it works

`main.py` (Python standard library only) writes the one-line entry to `entry.txt` in the directory named by `MAKEFUN_OUTPUT_DIR` (falling back to `/output`), then reads it back and asserts it matches exactly and fits the 1–200 character gate.

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
