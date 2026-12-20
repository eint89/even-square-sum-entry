"""Sum of squares of the even integers in one long input line.

The grader mounts a single file /input/<id>.in holding one line of
space-separated decimal integers and expects the answer in
/output/<id>.out under the same id.  Integers may be negative and may
carry up to a thousand digits, so the arithmetic is exact big-integer
work; odd values contribute nothing.

Speed notes: parity is decided from the final digit byte of each token,
so odd tokens are skipped without ever being parsed into an integer.
Only even tokens go through int() and get squared.
"""

import os
import sys

# Answer can reach roughly two thousand digits; lift the int<->str
# conversion ceiling well past anything the stated bounds can produce.
sys.set_int_max_str_digits(100000)

EVEN_LAST_DIGITS = frozenset(b"02468")


def solve(data):
    """Return the sum of squares of the even integers in *data* (bytes)."""
    total = 0
    even_digits = EVEN_LAST_DIGITS
    parse = int
    for token in data.split():
        if token[-1] in even_digits:
            value = parse(token)
            total += value * value
    return total


def main():
    names = sorted(n for n in os.listdir("/input") if n.endswith(".in"))
    if not names:
        names = sorted(os.listdir("/input"))
    name = names[0]
    with open(os.path.join("/input", name), "rb") as handle:
        data = handle.read()
    answer = str(solve(data)).encode() + b"\n"
    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", stem + ".out"), "wb") as handle:
        handle.write(answer)


if __name__ == "__main__":
    main()
