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
    for i, next in enumerate(text):
        if next in "([{":
            # Process opening bracket, write your code here
            pass

        if next in ")]}":
            # Process closing bracket, write your code here
            pass


def main():
    text = input()
    mismatch = find_mismatch(text)
    # Printing answer, write your code here


class TestCases(unittest.TestCase):
    """Check the output for each named input."""

    def test_inputs(self) -> None:
        """Send one line to the program and compare its printed result."""
        # Each row contains a name, the input line, and the expected output.
        cases = [
            ("sample_1", "[]", "Success"),
            ("sample_2", "{}[]", "Success"),
            ("sample_3", "[()]", "Success"),
            ("sample_4", "(())", "Success"),
            ("sample_5", "{[]}()", "Success"),
            ("sample_6", "{", "1"),
            ("sample_7", "{[}", "3"),
            ("sample_8", "foo(bar);", "Success"),
            ("sample_9", "foo(bar[i);", "10"),
            ("no_brackets", "x=42;", "Success"),
            ("closing_before_opening", "]()", "1"),
            ("first_of_two_extra_closings", "[])}", "3"),
            ("earliest_unmatched_opening", "a{b[()", "2"),
            ("maximum_length_nested", "(" * 50_000 + ")" * 50_000, "Success"),
            ("maximum_length_error_at_end", "x" * 99_999 + "]", "100000"),
        ]

        for name, input_text, expected in cases:
            with self.subTest(case=name):
                result = subprocess.run(
                    [sys.executable, __file__],
                    input=input_text + "\n",
                    text=True,
                    capture_output=True,
                    check=True,
                    timeout=5,
                )
                self.assertEqual(result.stdout.strip(), expected)


if __name__ == "__main__":
    main()
