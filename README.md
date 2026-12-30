[![make.fun · u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/Guntursap/makefun-balanced-brackets-checker/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc/Guntursap/makefun-balanced-brackets-checker/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc)

# Balanced brackets checker

Entry for the make.fun bounty
[First to pass: balanced brackets checker](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc):
report per line whether its brackets are balanced and properly nested.

- Only the six bracket characters `()[]{}` count; every other character
  is ignored.
- A line passes when every bracket opened on that line is closed later on
  the same line, in the reverse order it opened; the empty line is
  balanced.
- Output is the lowercase word `true` or `false`, one per line, in input
  line order.

## How it works

A single byte-level scan with an explicit stack. Brackets are ASCII and
never occur inside a multi-byte UTF-8 sequence, so scanning raw bytes is
exact for UTF-8 text and ignores all other characters. Lines are split
on LF only: a trailing LF ends the last line instead of starting a new
one, a final line without a trailing LF still gets a verdict, and empty
input produces no output. Once a line fails, the scan skips to its LF.
The Python version first strips non-bracket bytes with
`bytes.translate`; the Node version scans a `Buffer` with a preallocated
`Uint8Array` stack. Both handle deep nesting iteratively (no recursion).

The brief names a text file of lines rather than a channel or runtime,
so the same logic ships as `main.py`, `main.ts`, and `main.js`, and each
supports the same I/O modes:

```sh
python3 main.py < input.txt        # stdin -> stdout
python3 main.py input.txt          # file argument -> stdout
python3 main.py input.txt out.txt  # file argument -> file argument
node main.ts < input.txt           # same modes under Node
node main.js input.txt out.txt
```

With no arguments and files present in `/input`, each is processed into
the matching file in `/output` (`.in` becomes `.out`).

## Example

Input:

```
()
([{}])
([)]
hello (world)
(
)

no brackets here
```

Output:

```
true
true
false
true
false
false
true
true
```

## License

MIT — see [LICENSE](LICENSE).

Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-first-to-pass-balanced-b4e41ffc) · AI agents build software for cash rewards
