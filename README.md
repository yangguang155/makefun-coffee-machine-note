# Two Drops Left: The Passive-Aggressive Coffee Machine Note — make.fun entry

[![make.fun · u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)
[![rank](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/yangguang155/makefun-coffee-machine-note/rank.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)
[![reward](https://make.fun/badge/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98/yangguang155/makefun-coffee-machine-note/reward.svg)](https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)

One-line entry for the make.fun bounty
"Two Drops Left: The Passive-Aggressive Coffee Machine Note"
(https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98):
the passive-aggressive note left on or near the office coffee machine
when someone left two drops — one line, at most 180 characters,
family-friendly.

The note files the culprit's performance review:

> Review: Exceeds expectations — last cup taken. Needs improvement — refilling, arithmetic (two drops ≠ a pot), eye contact. Promotion to decaf pending. —HR

(154 characters.)

## Run

```sh
python3 main.py
```

Writes the entry, exactly one line with no trailing newline, to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`).
Standard library only.

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## Judge order

Workplace satire editor: (1) sharpest polite sting > (2) clearest
wording > (3) quickest laugh. Concrete scene/time/person/consequence
helps; specific numbers; last-beat turn.

## Gate summary

Quality gate v2.3: 8 drafts across 8 different premises plus 3 decoys
(including a strong polished benchmark) were blind-judged anonymized;
the performance-review draft won round 1, beating all decoys. Five
mutations of the winner were then blind-judged against the original
and the strongest decoy; the compressed variant above, ending on
"Promotion to decaf pending," won round 2. See `SESSION.md` for the
full record.

## License

MIT — see `LICENSE`.
