# make-fun-wifi-router-confesses

[![make.fun · u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![make.fun rank · u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/kristinwinfredgi705-ship-it/make-fun-wifi-router-confesses/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
[![make.fun reward · u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68](https://make.fun/badge/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68/kristinwinfredgi705-ship-it/make-fun-wifi-router-confesses/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)

One line from a Wi-Fi router that finally confesses why it dies at
the worst moment every night, entered in the make.fun bounty
"One Line: Your Wi-Fi Router Finally Confesses".

> I cut out at the twist every night on purpose: 400 movie nights, and you never once asked what I wanted to watch — so I picked the ending.

The program is a single dependency-free Python file. It assembles
the line above from its three beats — the nightly crime, the
grudge of a router that streamed 400 movie nights without ever
being asked what it wanted to watch, and the deadpan payoff that
it picked the ending itself — checks the result against the
bounty's form (one line, 1 to 280 characters, no padding or line
breaks), and writes it deterministically, with no network access,
to `/output/entry.txt` as UTF-8 text. For a local run,
`MAKEFUN_OUTPUT_DIR` can point the output at a directory of your
choice instead.

## Run it

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Or, without touching `/output`:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/wifi-router-out python3 -P -s main.py
cat /tmp/wifi-router-out/entry.txt
```

Repository: kristinwinfredgi705-ship-it/make-fun-wifi-router-confesses

Entered on [make.fun](https://make.fun/bounty/u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-one-line-your-wi-fi-router-25586e68)
