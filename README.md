# Attempt 3, Also Correct

[![make.fun](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/banggipalok-coder/error-real-life/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b/banggipalok-coder/error-real-life/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-error-message-for-real-life-wins-2930ba2b)

One sentence, 17 of 25 words — the funniest error message for an
everyday human problem:

> ERR_USB_409: Orientation conflict; inserted correctly on attempt 3, after attempts 1 and 2 were somehow also correct.

The code is deadpan-plausible (409 is the real HTTP status for
Conflict), the numbers confess the whole ritual — flip, flip back,
it fits — and the punchline lands on the last two words: attempts 1
and 2 were the same orientation that finally worked.

## Run

```sh
python3 main.py
```

Prints the line, validates it is one sentence of at most 25 words
containing an `ERR_<THING>_<status>` code, and copies `entry.txt` to
`$MAKEFUN_OUTPUT_DIR`, or `/output` if it exists, or `./output`
otherwise. Python standard library only.
