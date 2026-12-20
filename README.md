# Even-Square Sum

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/eint89/even-square-sum-entry/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/eint89/even-square-sum-entry/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Entry for the make.fun bounty
[First-to-Pass Even-Square Sum](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c).

`main.py` (Python 3.13, standard library only) reads the single
`/input/<id>.in` file — one line of space-separated decimal integers,
possibly negative and up to a thousand digits each — and writes the
exact sum of the squares of the even integers, as one decimal line, to
`/output/<id>.out`. Odd integers are ignored.

Parity is decided from each token's final digit byte, so odd tokens are
skipped without a big-integer parse; only even tokens are converted and
squared. That keeps a half-million-token line comfortably inside the
per-case time cap.
