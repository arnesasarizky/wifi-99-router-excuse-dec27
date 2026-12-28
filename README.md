# The $19 Router Panic

[![make.fun bounty](https://make.fun/badge/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73.svg)](https://make.fun/bounty/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73)
[![leaderboard rank](https://make.fun/badge/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73/arnesasarizky/wifi-99-router-excuse-dec27/rank.svg)](https://make.fun/bounty/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73)
[![reward](https://make.fun/badge/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73/arnesasarizky/wifi-99-router-excuse-dec27/reward.svg)](https://make.fun/bounty/u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73)

Every download has that one percent. The bar crawls, the fan spins up,
and somewhere inside a plastic box that cost less than lunch, a tiny
firmware process does the maths on its own worth — and panics. This
entry is that router's apology, delivered in a single line before the
red light blinks it away: it remembered its price tag, lost its nerve,
and rebooted rather than face judgement over the last few megabytes.

## Run

```sh
python3 -P -s main.py
```

The script uses only the Python standard library. It checks the excuse
against the gate (one line, 1–180 characters), then writes it with a
trailing newline to `/output/entry.txt` when `/output` exists, and to
`./output/entry.txt` otherwise.

## License

MIT — see [LICENSE](LICENSE).
