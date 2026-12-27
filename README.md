# First to Pass: Balanced Brackets Checker

[![make.fun](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/zetinhere/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/rank.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/zetinhere/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/reward.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

For each line of the input file, report whether its `()`, `[]` and `{}`
brackets are balanced and properly nested: one lowercase `true` or
`false` per line, in order. Every other character is ignored, wherever
it stands — inside quotes, after a backslash, in comments or tags.

`main.py` (Python 3.13, pure standard library) reads the single
`/input/<id>.in` file and writes `/output/<id>.out`, honouring
`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` when they are set.

How it stays exact and fast:

- Lines end at LF and nowhere else, so the file is handled as bytes
  and never split with `splitlines`: vertical tabs, form feeds,
  U+0085, U+2028, U+2029, NULs and a byte-order mark stay inside their
  line and are simply ignored, and empty first/last lines keep their
  verdicts.
- UTF-8 multibyte sequences never contain ASCII bracket or LF bytes,
  so byte-level scanning is exact for every script and emoji, and
  look-alike brackets from other scripts never count.
- `bytes.translate` strips everything except LF and the six brackets
  in C; a single pass with an explicit stack of expected closers then
  decides each line, so nests thousands of brackets deep cost no call
  stack and a 12 MB / 500,000-line file is handled in well under a
  second.
