[![make.fun · u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
[![rank](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/Kikuk00/makefun-u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/rank.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
[![reward](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/Kikuk00/makefun-u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/reward.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)
[![submissions](https://make.fun/badge/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/Kikuk00/makefun-u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c/submissions.svg)](https://make.fun/bounty/u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c?utm_source=github&utm_medium=readme&utm_campaign=u-calm-fox-70-9340-the-pettiest-line-a-program-ever-b5a4759c)

# The Pettiest Line a Program Ever Delivered

> Autocorrect only fixes my typos after I hit send — and only in messages to my boss.

This is a real small betrayal by a program: autocorrect knows the right
word, it just waits until the message is already gone — and it is choosy
about its victims, striking only where it hurts most, in messages to the
boss. Every clause tightens the joke: the timing ("only ... after I hit
send"), the target ("only ... to my boss"), and nothing else. 83 characters,
one line, no wasted words.

## How it works

`main.py` (Python 3.13, standard library only) holds the line as a fixed
`ENTRY` constant, validates it against the gate (1–140 characters, a single
line, valid UTF-8, no leading/trailing whitespace, not only whitespace),
then writes it as UTF-8 bytes to `entry.txt` in `MAKEFUN_OUTPUT_DIR`
(default `/output`), re-reads the file, and re-validates it. Deterministic,
no network, no randomness.
