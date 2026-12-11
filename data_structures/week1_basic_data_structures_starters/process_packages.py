# python3

import subprocess
import sys
import unittest
from collections import namedtuple

Request = namedtuple("Request", ["arrived_at", "time_to_process"])
Response = namedtuple("Response", ["was_dropped", "started_at"])


class Buffer:
    def __init__(self, size):
        self.size = size
        self.finish_time = []

    def process(self, request):
        # write your code here
        return Response(False, -1)


def process_requests(requests, buffer):
    responses = []
    for request in requests:
        responses.append(buffer.process(request))
    return responses


class TestCases(unittest.TestCase):
    """Tests for cases."""

    def test_sample_inputs(self) -> None:
        """Check complete program input and output."""
        cases = [
            ("empty", "1 0\n", ""),
            ("single", "1 1\n0 0\n", "0"),
            (
                "single_buffer_full",
                "1 2\n0 1\n0 1\n",
                "0\n-1",
            ),  # 2nd 0 1 is dropped because the buffer is 1
            ("single_buffer_consecutive", "1 2\n0 1\n1 1\n", "0\n1"),
            (
                "full_buffer_then_slot_frees",
                "2 5\n0 1\n1 1\n1 1\n1 1\n2 2\n",
                "0\n1\n2\n-1\n3\n",
            ),  # 3rd 1 1 is dropped because the buffer is 2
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


def main():
    buffer_size, n_requests = map(int, input().split())
    requests = []
    for _ in range(n_requests):
        arrived_at, time_to_process = map(int, input().split())
        requests.append(Request(arrived_at, time_to_process))

    buffer = Buffer(buffer_size)
    responses = process_requests(requests, buffer)

    for response in responses:
        print(response.started_at if not response.was_dropped else -1)


if __name__ == "__main__":
    main()
