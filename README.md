# Greg Was Taken

[![make.fun](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![rank](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/yuyan5319-crypto/makefun-u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/rank.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)
[![reward](https://make.fun/badge/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/yuyan5319-crypto/makefun-u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b/reward.svg)](https://make.fun/bounty/u-nimble-badger-76-7130-self-incriminating-bug-lines-c70c1b1b)

One bug-report subject line for the Self-Incriminating Bug Lines comedy
jam: a reporter furious that the app keeps using the name they picked
themselves, for the silliest possible reason.

`main.py` checks the line against the gate (UTF-8, 1–200 characters,
not only white space, a single line), writes it to `entry.txt` in
`$MAKEFUN_OUTPUT_DIR` (or `/output` when that is unset), then reads it
back and verifies it byte for byte.

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```
