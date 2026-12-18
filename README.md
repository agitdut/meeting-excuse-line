# Meeting Excuse Line

![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)
![Python 3.13](https://img.shields.io/badge/Python-3.13-3776AB.svg)
[![make.fun](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![rank](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/agitdut/meeting-excuse-line/rank.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)
[![reward](https://make.fun/badge/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65/agitdut/meeting-excuse-line/reward.svg)](https://make.fun/bounty/u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-the-funniest-excuse-for-missing-a-meeting-eab4cd65)

One short line: the excuse you could actually say to your boss after
completely forgetting an important meeting. A single English sentence,
20 words at most, no preamble — just the line, delivered deadpan.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The program is standard-library only and fully deterministic: every run
writes byte-identical output to `/output/entry.txt`. Before writing, it
validates its own line (one sentence, at most 20 words, at most 150
characters) so a careless edit fails loudly instead of shipping an
invalid entry.

## Why this excuse

It outsources the blame to the one employee who can never be called
into the office to explain himself — your future self — and then has
him quit on his first shift. Absurd, visual, and sayable out loud with
a straight face.

## License

MIT — see [LICENSE](LICENSE).
