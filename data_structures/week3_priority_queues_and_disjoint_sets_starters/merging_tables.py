# python3

import subprocess
import sys
import unittest


class Database:
	def __init__(self, row_counts):
		self.row_counts = row_counts
		self.max_row_count = max(self.row_counts)
		n_tables = len(row_counts)
		self.ranks = [1] * n_tables
		self.parents = list(range(n_tables))

	def merge(self, dst, src):
		src_parent = self.get_parent(src)
		dst_parent = self.get_parent(dst)

		if src_parent == dst_parent:
			return False

		if self.ranks[src_parent] > self.ranks[dst_parent]:
			self.parents[dst_parent] = src_parent
			self.row_counts[src_parent] += self.row_counts[dst_parent]
			self.row_counts[dst_parent] = 0
			self.max_row_count = max(self.row_counts[src_parent], self.max_row_count)
		else:
			self.parents[src_parent] = dst_parent
			if self.ranks[src_parent] == self.ranks[dst_parent]:
				self.ranks[dst_parent] += 1
			self.row_counts[dst_parent] += self.row_counts[src_parent]
			self.row_counts[src_parent] = 0
			self.max_row_count = max(self.row_counts[dst_parent], self.max_row_count)
		return True

	def get_parent(self, table):  # symlink
		# find parent and compress path
		if self.parents[table] != table:
			self.parents[table] = self.get_parent(self.parents[table])
		return self.parents[table]

class TestCases(unittest.TestCase):
    """Tests for cases."""

    def test_sample_inputs(self) -> None:
        """Check complete program input and output."""
        cases = [
            ("sample_1", "5 5\n1 1 1 1 1\n3 5\n2 4\n1 4\n5 4\n5 3\n", "2\n2\n3\n5\n5"),
            ("sample_2",
                "6 4\n10 0 5 0 3 3\n6 6\n6 5\n5 4\n4 3\n", 
                "10\n10\n10\n11"),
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
	n_tables, n_queries = map(int, input().split())
	counts = list(map(int, input().split()))
	assert len(counts) == n_tables
	db = Database(counts)
	for i in range(n_queries):
		dst, src = map(int, input().split())
		db.merge(dst - 1, src - 1)
		print(db.max_row_count)


if __name__ == "__main__":
	main()
