# The Cold-Email Subject Line Formula

[![make.fun · u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/cryptokom-tech/cold-email-subject-line-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/cryptokom-tech/cold-email-subject-line-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![python](https://img.shields.io/badge/python-3.13-blue)](main.py)

One reusable fill-in subject-line formula and one filled example, under 40 words total, that gets a busy stranger to open a cold email. Entry for the [make.fun bounty](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68).

## The entry

> **Formula:** "How [Company] can [Specific result] in [Timeframe]"
>
> **Example:** "How Acme can cut churn 20% in 30 days"

18 words, ~111 characters. Three obvious slots — `[Company]`, `[Specific result]`, `[Timeframe]` — so the same formula works for another recipient, another offer and another sender without rewriting. The example follows the formula exactly: a concrete, numbered result (`cut churn 20%`) for a named company in a concrete timeframe (`30 days`), in the classic "How X can Y" shape a busy stranger reads at a glance, with no spam gimmick.

## Files

- `main.py` — writes the entry text to `/output/entry.txt` (stdlib only).
- `candidates.py` — the five candidate formulas judged against the published brief, and why D won.
- `LICENSE` — MIT.

## Run locally

```sh
python3 -P -s main.py   # writes /output/entry.txt
```
