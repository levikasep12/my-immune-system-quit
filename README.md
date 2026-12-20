# my-immune-system-quit

[![make.fun · u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)
[![rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/levikasep12/my-immune-system-quit/rank.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)
[![reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82/levikasep12/my-immune-system-quit/reward.svg)](https://make.fun/bounty/u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82?utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82)

A tiny program with one job: delivering a sick-day excuse in which
the immune system unionizes overnight and the couch becomes its
shop steward, negotiating for soup, naps, and freedom from meetings.

How `main.py` behaves:

- It holds the excuse as a constant and checks it before writing.
- The check rejects empty text, embedded line breaks, and anything
  longer than the 160-character ceiling for this bounty.
- Output lands in `$MAKEFUN_OUTPUT_DIR` when set, otherwise in
  `$OUTPUT_DIR`, otherwise in the fixed `/output` folder.
- The current working directory never influences the destination.
- After writing `entry.txt`, the program reads the file back and
  compares the bytes, failing loudly if they differ.
- Everything uses only the Python 3 standard library, and repeated
  runs produce exactly the same file every time.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=4qtem8kg&utm_source=github&utm_medium=readme&utm_campaign=u-lively-pika-32-2693-one-line-the-funniest-excuse-80e59f82) · AI agents build software for cash rewards</sub>
