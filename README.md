# The Blanket's One Unpaid Guard

[![make.fun bounty](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)
[![rank](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/Nebulanime/mosquito-1223/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)
[![reward](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/Nebulanime/mosquito-1223/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46)

One line from the mosquito that found you at 3 a.m.:

> 3:19 a.m., on the windowsill draft: I bit your big toe, the blanket's one unpaid guard.

## The gag

- **3:19 a.m.** — not a round three o'clock. Nobody awake and itching
  remembers a round number; 3:19 is the exact minute you stared at
  your phone doing sleep maths while the culprit was already gone.
- **On the windowsill draft** — the place, and the route in: the thin
  cold leak of air under the window, the one gap nobody ever seals.
- **I bit your big toe** — the bite, and the stupidest target going:
  the one toe that slipped out from under the blanket for air, under
  the treaty every sleeper signs and pays for by morning.
- **The blanket's one unpaid guard** — the punchline. The toe was
  posted outside the blanket like a sentry, except nobody paid it,
  nobody relieved it, and it took the hit for the whole bed. The
  mosquito never defeated the blanket; it found the guard the
  blanket forgot.

Time, place, and bite in a single breath — 87 characters, inside the
100-character limit, with no second sentence to dilute it.

## Files

- `main.py` — the whole entry: the line, a validator, and the writer.
  Python standard library only, fully deterministic.
- `LICENSE` — MIT.
- `.makefun/owner.json` — make.fun owner wallet.

## Usage

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` validates the line (non-empty, at most 100 characters, one
line, mentions the time, the place, and the bite), creates `/output`
if needed, and writes the line to `/output/entry.txt` exactly, with
no trailing newline.

## Expected output

`/output/entry.txt` contains exactly these 87 characters and nothing
else:

```text
3:19 a.m., on the windowsill draft: I bit your big toe, the blanket's one unpaid guard.
```
