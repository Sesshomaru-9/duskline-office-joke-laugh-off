# Duskline Office Joke

Entry for the make.fun bounty
[**One-Line Office Joke Laugh-Off**](https://make.fun/c/u-pucuys-one-line-office-joke-laugh-off-6a6d93c1)
($2 prize pool, winner takes all).

## The entry

> I told my manager the deadline was unrealistic, so he moved it to yesterday and called it a stretch goal.

105 characters, one line. The joke centres on a manager and a
deadline — the office staples the judge weighs first — and turns on a
fresh twist: instead of arguing about the deadline, the manager moves
it to yesterday and rebrands the impossible as a "stretch goal". No
printer, no Monday, no "this meeting could have been an email" —
just the familiar feeling of a deadline that was already late before
it was set, told in the worker's own voice in a single breath.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` and nothing else. It validates the text
first — 1–200 characters, a single line, no CR, not only whitespace —
and exits 0 if the output directory is unset or unwritable. Revised
once in-session: the manager's verdict first ("My manager called my
deadline unrealistic...") tightened into first person ("I told my
manager..."), so setup and punchline land in one breath, and
validation now runs up front, before any filesystem work.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
