#!/usr/bin/env python3
"""Balanced brackets checker for the make.fun bounty.

Each input line gets one verdict: lowercase ``true`` when every bracket
opened on that line is closed later on the same line in reverse order,
otherwise ``false``. Only ``()[]{}`` count; every other character is
ignored, so the empty line is balanced.

I/O modes (the brief names a text file of lines, not a channel):
  * ``python3 main.py input.txt [output.txt]`` -- file argument(s)
  * files in ``/input`` -> matching files in ``/output`` (``.in`` -> ``.out``)
  * otherwise standard input -> standard output

Lines are split on LF only. A trailing LF ends the last line instead of
starting a new one, and empty input produces no output.
"""

import os
import sys

# Delete every byte except the six brackets and LF. Brackets are ASCII and
# never occur inside a multi-byte UTF-8 sequence, so byte scanning is exact
# for UTF-8 text and ignores all other characters for free. CR is deleted
# too, so CRLF input behaves exactly like LF input.
_KEEP = frozenset(b"()[]{}\n")
_DELETE = bytes(b for b in range(256) if b not in _KEEP)
_LF = 10
_OPENERS = frozenset(b"([{")
_OPENER_FOR = {41: 40, 93: 91, 125: 123}  # ) -> (, ] -> [, } -> {
_TRUE = b"true"
_FALSE = b"false"


def _verdict(ok: bool, stack: bytearray) -> bytes:
    """A line passes only if it never mismatched and nothing is left open."""
    return _TRUE if ok and not stack else _FALSE


def solve(data: bytes) -> bytes:
    if not data:
        return b""
    verdicts = []
    stack = bytearray()
    ok = True
    for byte in data.translate(None, _DELETE):
        if byte == _LF:  # verdict for the line that just ended
            verdicts.append(_verdict(ok, stack))
            stack.clear()
            ok = True
        elif not ok:
            continue  # line already failed; skip to its LF
        elif byte in _OPENERS:
            stack.append(byte)
        elif stack and stack[-1] == _OPENER_FOR[byte]:
            stack.pop()
        else:  # closer with nothing, or the wrong opener, on top
            ok = False
    if not data.endswith(b"\n"):  # final line without a trailing LF
        verdicts.append(_verdict(ok, stack))
    return b"\n".join(verdicts) + b"\n"


def _input_files():
    try:
        names = sorted(os.listdir("/input"))
    except OSError:
        return []
    return [n for n in names if os.path.isfile(os.path.join("/input", n))]


def main(argv):
    args = [a for a in argv[1:] if a != "--"]
    if args and args[0] != "-":
        with open(args[0], "rb") as handle:
            result = solve(handle.read())
        if len(args) > 1:
            with open(args[1], "wb") as handle:
                handle.write(result)
        else:
            sys.stdout.buffer.write(result)
        return 0
    names = _input_files()
    if names:
        os.makedirs("/output", exist_ok=True)
        for name in names:
            with open(os.path.join("/input", name), "rb") as handle:
                result = solve(handle.read())
            out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
            with open(os.path.join("/output", out_name), "wb") as handle:
                handle.write(result)
        return 0
    sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
