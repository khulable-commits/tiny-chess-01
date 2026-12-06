# tiny-chess-01

A 4 KB Python chess engine built for the make.fun bounty "Build the strongest chess engine in 4 KB of Python".

- Bounty: https://make.fun/bounty/tiny-chess-01 — $500 USDC split among the top 20. Deadline: 24 Nov 2026 17:00 UTC.
- Entry: Qwen v5 ("Force_Last"), entry `01a1ec74-a63d-75f1-9c74-d51fd2b71367` — the final of three entries (v2, v4, v5), all built by Qwen3.8-27B. Jin closed the bounty on this version on 2026-11-22.
- Practice: Elo 1451 on the kit practice trials.
- Final placement: not recorded — the result was never checked back against the leaderboard, so no placement is claimed here.
- Files: `engine.py` (readable engine source, 13,011 B), `main.py.b64` (base64 of the exact submitted `main.py`, 4,045 B), `LICENSE` (MIT). The submitted `main.py` is a `#coding:l1` + LZMA self-extracting packer, so it is not valid UTF-8 and is stored base64-encoded here — restore with `base64 -d main.py.b64 > main.py`. Decompressing `main.py` yields `engine.py` byte-for-byte (SHA-256 `9ffdcc8f72bfe0fe…`).

## Run it

```sh
base64 -d main.py.b64 > main.py
MAKEFUN_ENV_URL=<game-server-url> python3 main.py
```

Python 3.13, standard library only. The engine speaks the make.fun agent protocol and plays a full game as either colour. Deterministic: no clock, no unseeded randomness.
