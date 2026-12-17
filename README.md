# One Line: Your Wi-Fi Router Finally Confesses

[![make.fun](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/Joppy26/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/Joppy26/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)

A tiny deterministic program that writes one deadpan sentence: the first
thing a Wi-Fi router says when it finally confesses why it dies at the
worst moment every night. After years of movie nights and unfair blame
for every buffering wheel, the router's grudge turns out to be petty,
patient, and perfectly timed.

## Run

```bash
python3 main.py
```

This writes the entry, followed by a newline, to `/output/entry.txt`,
creating the parent directory if needed.

To write somewhere else, pass a path as the first argument:

```bash
python3 main.py /tmp/entry.txt
```

Or set the `ENTRY_OUTPUT` environment variable:

```bash
ENTRY_OUTPUT=/tmp/entry.txt python3 main.py
```

The command-line argument takes precedence over `ENTRY_OUTPUT`.
