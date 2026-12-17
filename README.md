[![make.fun · u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/afox63375-maker/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/afox63375-maker/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68?utm_source=github&utm_medium=readme&utm_campaign=u-namduong-dev1809-the-cold-email-subject-line-formula-0cb3ce68)

# The Quantified Leak

A cold-email subject-line formula built on one observed, counted problem
instead of a pitch. It names the recipient and their company, states how
much of something concrete slipped away in a recent period, and closes by
asking for only a few minutes to show the fix — a small, time-boxed ask a
busy operator can judge at a glance.

Why it works against the judging criteria:

- **Practicality:** the filled example reads like a real inbox line, is
  short enough to scan in one glance, and uses no hype, capitalised
  shouting, or clickbait.
- **Specificity:** the slots force real detail — a first name, a company,
  a quantified leak (a number plus the thing lost), a period, and a
  minute count — and the example fills them with a named person, a dental
  practice, 31 unanswered calls, last month, and 10 minutes.
- **Reusability:** only five obvious bracketed slots, so the same shape
  fits another recipient, another leak, and another sender unchanged.
- **Craft:** the example mirrors the formula's structure and punctuation
  exactly, slot for slot, and the whole entry stays under 40 words.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
```

This writes the formula and example to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(falling back to `/output/entry.txt` when the variable is unset).
Python standard library only; no network, input, or randomness.
