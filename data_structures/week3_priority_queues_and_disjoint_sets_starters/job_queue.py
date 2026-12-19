# python3

import subprocess
import sys
import unittest
from collections import namedtuple
from queue import PriorityQueue

AssignedJob = namedtuple("AssignedJob", ["started_at", "worker"])


def assign_jobs(n_workers, jobs):
    result = []
    pq = PriorityQueue()
    for i in range(n_workers):
        pq.put(AssignedJob(0, i))
    
    for job in jobs:
        next_worker = pq.get()
        result.append(AssignedJob(next_worker.started_at, next_worker.worker))
        new_started_at = next_worker.started_at + job
        pq.put(AssignedJob(new_started_at, next_worker.worker))

    return result

class TestCases(unittest.TestCase):
    """Tests for cases."""

    def test_sample_inputs(self) -> None:
        """Check complete program input and output."""
        cases = [
            ("sample_1", "2 5\n1 2 3 4 5\n", "0 0\n1 0\n0 1\n1 2\n0 4"),
            ("sample_2",
                "4 20\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n", 
                "0 0\n1 0\n2 0\n3 0\n0 1\n1 1\n2 1\n3 1\n0 2\n1 2\n2 2\n3 2\n0 3\n1 3\n2 3\n3 3\n0 4\n1 4\n2 4\n3 4"),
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
    n_workers, n_jobs = map(int, input().split())
    jobs = list(map(int, input().split()))
    assert len(jobs) == n_jobs

    assigned_jobs = assign_jobs(n_workers, jobs)

    for job in assigned_jobs:
        print(job.worker, job.started_at)


if __name__ == "__main__":
    main()