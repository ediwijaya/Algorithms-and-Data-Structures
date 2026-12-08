# python3

import queue
import subprocess
import sys
import unittest


class Node:
    def __init__(self, parent=None):
        self.parent = parent
        self.child = []
        self.level = 0


class TreeBuilder:
    def __init__(self, n_nodes, parent_list):
        self.n_nodes = n_nodes
        self.parent_list = parent_list
        self.nodes = [Node() for _ in range(self.n_nodes)]
        self.build_tree()

    def build_tree(self):
        for child_index, parent_index in enumerate(self.parent_list):
            if parent_index == -1:
                self.root = child_index
            else:
                self.nodes[parent_index].child.append(self.nodes[child_index])
                self.nodes[child_index].parent = self.nodes[parent_index]
        self.bfs()  # build the parent and child connection

    def bfs(self):
        q = queue.Queue()
        root = self.nodes[self.root]  # It is guaranteed that there is exactly 1 root
        q.put(root)
        while not q.empty():
            curr_node = q.get()
            if curr_node.parent is not None:
                curr_node.level = curr_node.parent.level + 1
            else:
                curr_node.level = 1
            for child in curr_node.child:
                q.put(child)


def compute_height(n, parents):
    # Replace this code with a faster implementation
    tree = TreeBuilder(n, parents)
    max_height = max(node.level for node in tree.nodes)
    return max_height


class TestCases(unittest.TestCase):
    """Tests for cases."""

    def test_sample_inputs(self) -> None:
        """Check complete program input and output."""
        cases = [
            ("sample_1", "5\n4 -1 4 1 1\n", "3"),
            ("sample_2", "5\n-1 0 4 0 3\n", "4"),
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
    n = int(input())
    parents = list(map(int, input().split()))
    print(compute_height(n, parents))


if __name__ == "__main__":
    main()
