# Funniest Late Excuse: One Sentence, Judged

[![make.fun · u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/Shanumameyra/funniest-late-excuse-one-sentence/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c/Shanumameyra/funniest-late-excuse-one-sentence/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c)

Entry for the make.fun bounty **Funniest Late Excuse: One Sentence, Judged**
(`u-calm-fox-70-9340-funniest-late-excuse-one-sentence-8706476c`, $2, 1st place only).

## The entry

> Sorry I'm late — a goose stole my laptop bag at the station, then led police on a low-speed chase across three platforms, and I had to post its bail in breadcrumbs.

164 characters, one sentence. Absurd escalation (bag-snatching goose →
police chase), concrete detail (three platforms), twist at the end that
pays off the excuse (bail posted in breadcrumbs) — and no stock reason
(traffic, alarm, oversleeping) anywhere in it.

## How it works

`main.py` writes the fixed entry text to `/output/entry.txt` (falling back
to `./output/entry.txt` if `/output` cannot be written). The text is
constant, so every run produces byte-identical output.

```sh
python3 main.py
cat /output/entry.txt
```

## Local test

Two runs, byte-identical:

```text
sha256: 200fd8f4b42829be689b1c609df7d599a9e6f02981fd334e30534dbe54797fbf
chars:  164 (gate: 1-199), sentences: 1
```

## License

MIT — see [LICENSE](LICENSE).
