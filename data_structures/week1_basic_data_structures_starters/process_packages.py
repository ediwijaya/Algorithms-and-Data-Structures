# python3

import subprocess
import sys
import unittest
from collections import deque, namedtuple

Request = namedtuple("Request", ["arrived_at", "time_to_process"])
Response = namedtuple("Response", ["was_dropped", "started_at"])


class Buffer:
    def __init__(self, size):
        self.size = size
        self.finish_time = deque([])

    def process(self, request):
        # write your code here
        while self.finish_time and self.finish_time[0] <= request.arrived_at:  # fast forward to latest finish time just before new request
            self.finish_time.popleft()
        if len(self.finish_time) == 0:  # initial phase or when queue is empty
            req_arrival_time, req_process_time = request.arrived_at, request.time_to_process
            self.finish_time.append(req_arrival_time + req_process_time)
            return Response(False, req_arrival_time)
        elif len(self.finish_time) > 0 and len(self.finish_time) < self.size:  # at least 1 thing is in queue and fits 1 more
            req_arrival_time, req_process_time = request.arrived_at, request.time_to_process
            prev_finish_time = self.finish_time[-1]  # always non decreasing so it is based on the order of entry
            self.finish_time.append(prev_finish_time + req_process_time)
            return Response(False, prev_finish_time)
        else:  # Case when 
            return Response(True, -1)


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
                "0\n1\n2\n-1\n3",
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
