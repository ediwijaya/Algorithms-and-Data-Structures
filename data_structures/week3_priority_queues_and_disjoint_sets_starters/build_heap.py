# python3

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch


class MinHeapBuilder:
	def __init__(self, data):
		self.data = data
		self.size = len(data)
		self.swaps = []  # must contains tuples
	
	@staticmethod
	def parent(index):
		return max((index - 1) // 2, 0)

	@staticmethod
	def left_child(index):
		return 2 * index + 1

	@staticmethod
	def right_child(index):
		return 2 * index + 2

	def sift_up(self, index):
		while index > 0 and self.data[self.parent(index)] > self.data[index]:  # parent <= child in min_heap
			self.swaps.append((self.parent(index), index))
			self.data[self.parent(index)], self.data[index] = self.data[index], self.data[self.parent(index)]
			index = self.parent(index)
	
	def sift_down(self, index):
		min_index = index  # choose smallest index with current heap index
		left_child = self.left_child(index)
		if left_child < self.size and self.data[left_child] < self.data[min_index]:
			min_index = left_child
		right_child = self.right_child(index)
		if right_child < self.size and self.data[right_child] < self.data[min_index]:
			min_index = right_child
		if index != min_index:
			self.swaps.append((index, min_index))
			self.data[min_index], self.data[index] = self.data[index], self.data[min_index]
			self.sift_down(min_index)

	def arrange_heap(self):
		for index in reversed(range(self.size)):
			self.sift_down(index)
		

def build_heap(data):
	"""Build a heap from ``data`` inplace.

	Returns a sequence of swaps performed by the algorithm.
	"""
	min_heap_builder = MinHeapBuilder(data)
	min_heap_builder.arrange_heap()
	swaps = min_heap_builder.swaps
	return swaps

class TestCases(unittest.TestCase):
	"""Tests for the heap builder's command-line output."""

	def assert_valid_heap_output(self, data: list[int], output: str) -> None:
		"""Check that the reported swaps turn the input into a min-heap.

		Args:
			data: The original input array.
			output: The program's standard output.
		"""
		heap = data.copy()
		size = len(heap)
		lines = output.splitlines()
		self.assertTrue(lines, "Missing swap count")
		swap_count = int(lines[0])
		swap_lines = lines[1:]
		self.assertEqual(swap_count, len(swap_lines), "Incorrect swap count")
		self.assertLessEqual(swap_count, 4 * size, "Too many swaps")

		for line in swap_lines:
			indices = line.split()
			self.assertEqual(len(indices), 2, f"Invalid swap line: {line!r}")
			first, second = map(int, indices)
			self.assertTrue(
				0 <= first < size and 0 <= second < size,
				f"Swap indices out of bounds: {line!r}",
			)
			heap[first], heap[second] = heap[second], heap[first]

		for child in range(1, size):
			parent = (child - 1) // 2
			self.assertLess(
				heap[parent],
				heap[child],
				f"Parent at index {parent} must be smaller than child at index {child}",
			)

	def test_sample_inputs(self) -> None:
		"""Run each sample in-process and validate its reported swaps."""
		cases = [
			("sample_0", [2, 1]),
			("sample_1", [5, 4, 3, 2, 1]),
			("sample_2", [1, 2, 3, 4, 5]),
			("sample_3", [3, 1, 4, 2]),
		]

		for name, data in cases:
			with self.subTest(case=name):
				values = " ".join(map(str, data))
				input_stream = io.StringIO(f"{len(data)}\n{values}\n")
				output_stream = io.StringIO()
				with patch("sys.stdin", input_stream), redirect_stdout(output_stream):
					main()
				self.assert_valid_heap_output(data, output_stream.getvalue())


def main():
	n = int(input())
	data = list(map(int, input().split()))
	assert len(data) == n

	swaps = build_heap(data)

	print(len(swaps))
	for i, j in swaps:
		print(i, j)


if __name__ == "__main__":
	main()