"""Balanced brackets checker.

Reads the single ``<id>.in`` file from the input directory and writes
``<id>.out`` to the output directory: one lowercase ``true``/``false``
line per input line, saying whether that line's (), [] and {} brackets
are balanced and properly nested.  Every other character is ignored.
Lines end at LF and nowhere else, so the input is handled as bytes:
UTF-8 multibyte sequences never contain ASCII bracket or LF bytes,
which makes byte-level scanning exact for any script, emoji, BOM or
NUL characters in the file.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

LF = 10
# Expected closer for each opener byte; 0 for every other byte.
EXPECTED = [0] * 256
EXPECTED[40] = 41    # ( -> )
EXPECTED[91] = 93    # [ -> ]
EXPECTED[123] = 125  # { -> }
# Delete every byte except LF and the six brackets.  bytes.translate
# does this filtering in C, so the Python loop below only ever sees
# bytes that can change a verdict, however much prose, code or
# multibyte text surrounds them.
_KEEP = {LF, 40, 41, 91, 93, 123, 125}
_DELETE = bytes(byte for byte in range(256) if byte not in _KEEP)

TRUE = b"true\n"
FALSE = b"false\n"


def solve(data):
    """Return the verdict bytes for a whole input file's bytes.

    One pass over the filtered stream with an explicit stack of the
    closers expected, innermost last.  The stack is a plain bytearray,
    so nests thousands of brackets deep cost no call stack.  A line is
    false as soon as a closer does not match the innermost opener (or
    nothing is open); the rest of that line is then skipped until its
    LF, and an opener left on the stack at the LF is also false.
    """
    if not data:
        return b""
    verdicts = []
    append = verdicts.append
    expected = EXPECTED
    stack = bytearray()
    ok = True
    for byte in data.translate(None, _DELETE):
        if byte == LF:
            append(TRUE if ok and not stack else FALSE)
            if stack:
                del stack[:]
            ok = True
        elif ok:
            closer = expected[byte]
            if closer:
                stack.append(closer)
            elif stack and stack[-1] == byte:
                stack.pop()
            else:
                ok = False
    if data[-1] != LF:
        # The brief promises a trailing LF; if one is ever missing,
        # the final partial line still gets its verdict.
        append(TRUE if ok and not stack else FALSE)
    return b"".join(verdicts)


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    names = sorted(os.listdir(input_dir))
    inputs = [name for name in names if name.endswith(".in")] or names
    if not inputs:
        return 0
    name = inputs[0]
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()
    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs(output_dir, mode=0o755, exist_ok=True)
    out_path = os.path.join(output_dir, stem + ".out")
    with open(out_path, "wb") as handle:
        handle.write(solve(data))
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
