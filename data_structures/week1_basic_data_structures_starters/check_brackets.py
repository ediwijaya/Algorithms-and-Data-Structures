# python3

import subprocess
import sys
import unittest
from collections import namedtuple

Bracket = namedtuple("Bracket", ["char", "position"])


def are_matching(left, right):
    return (left + right) in ["()", "[]", "{}"]


def find_mismatch(text):
    opening_brackets_stack = []
    bracket_pair = {"(": ")", "[": "]", "{": "}"}
    for i, next in enumerate(text):
        if next in "([{":
            # Process opening bracket, write your code here
            opening_brackets_stack.append(Bracket(next, i+1))
        elif next in ")]}":
            # Process closing bracket, write your code here
            if len(opening_brackets_stack) > 0:
                if bracket_pair[opening_brackets_stack[-1].char] == next:
                    opening_brackets_stack.pop()
                else:
                    return i + 1
            else:
                return i + 1
    return (
        "Success" if len(opening_brackets_stack) == 0 else opening_brackets_stack[-1].position
    )


def main():
    text = input()
    mismatch = find_mismatch(text)
    # Printing answer, write your code here
    print(mismatch)


class TestCases(unittest.TestCase):
    """Tests for cases."""

    def test_sample_inputs(self) -> None:
        """Check complete program input and output."""
        cases = [
            # ("sample_1", "[]\n", "Success"),
            # ("sample_2", "{}[]\n", "Success"),
            # ("sample_3", "[()]\n", "Success"),
            # ("sample_4", "(())\n", "Success"),
            # ("sample_5", "{[]}()\n", "Success"),
            # ("sample_6", "{\n", "1"),
            # ("sample_7", "{[}\n", "3"),
            # ("sample_8", "foo(bar);\n", "Success"),
            # ("sample_9", "foo(bar[i);\n", "10"),
            ("sample_10", "}\n", "1"),
            # ("sample_11", "[](()\n", "3"),
        ]

        for name, input_text, expected in cases:
            with self.subTest(case=name):
                result = subprocess.run(
                    [sys.executable, __file__],
                    input=input_text,
                    text=True,
                    capture_output=True,
                    check=True,
                )
                self.assertEqual(result.stdout.strip(), expected)


if __name__ == "__main__":
    main()
