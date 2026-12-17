# Two Hours Late, One Perfect Excuse

[![make.fun bounty](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![rank](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/yovmiar19/two-hours-late-excuse-entry/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)
[![reward](https://make.fun/badge/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3/yovmiar19/two-hours-late-excuse-entry/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-two-hours-late-one-perfect-excuse-ec3588d3)

A tiny Python program that writes one short text message to the boss
after waking up two hours late — under the 25-word limit and inside
the 1–180 character gate:

> Boss, sorry — woke up two hours late thinking it was Sunday. Made
> pancakes. Then remembered capitalism. Sprinting in.

The line was chosen from ten drafted candidates over two critique
rounds: stock alarm jokes were cut, and the winner keeps the explicit
two hours, the relatable Sunday confusion, a specific believable
detail, and flustered short fragments.

## Run

```sh
python3 main.py
```

Writes the message to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
environment variable is set, otherwise to `/output/entry.txt`. The
script asserts the word and character limits and verifies the file by
reading it back. Python 3, standard library only.
