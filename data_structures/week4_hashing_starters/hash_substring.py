# python3

import subprocess
import sys
import unittest


def read_input():
    return (input().rstrip(), input().rstrip())

def print_occurrences(output):
    print(' '.join(map(str, output)))

def get_occurrences(pattern, text):
    return [
        i 
        for i in range(len(text) - len(pattern) + 1) 
        if text[i:i + len(pattern)] == pattern
    ]

class TestCases(unittest.TestCase):
    """Tests for cases."""

    def test_sample_inputs(self) -> None:
        """Check complete program input and output."""
        cases = [
            ("sample_1",
                "aba\nabacaba\n",
                "0 4"),
            ("sample_2",
                "Test\ntestTesttesT\n", 
                "4"),
            ("sample_3",
                "aaaaa\nbaaaaaaa\n", 
                "1 2 3"),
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


if __name__ == '__main__':
    print_occurrences(get_occurrences(*read_input()))

