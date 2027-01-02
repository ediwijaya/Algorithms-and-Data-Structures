# python3

import subprocess
import sys
import unittest


class Query:

    def __init__(self, query):
        self.type = query[0]
        if self.type == 'check':
            self.ind = int(query[1])
        else:
            self.s = query[1]


class QueryProcessor:
    _multiplier = 263
    _prime = 1000000007

    def __init__(self, bucket_count):
        self.bucket_count = bucket_count
        # store all strings in one list
        self.elems = []

    def _hash_func(self, s):
        ans = 0
        for c in reversed(s):
            ans = (ans * self._multiplier + ord(c)) % self._prime
        return ans % self.bucket_count

    def write_search_result(self, was_found):
        print('yes' if was_found else 'no')

    def write_chain(self, chain):
        print(' '.join(chain))

    def read_query(self):
        return Query(input().split())

    def process_query(self, query):
        if query.type == 'check':
            # use reverse order, because we append strings to the end
            self.write_chain(cur for cur in reversed(self.elems)
                             if self._hash_func(cur) == query.ind)
        else:
            try:
                ind = self.elems.index(query.s)
            except ValueError:
                ind = -1
            if query.type == 'add':
                if ind == -1:
                    self.elems.append(query.s)
            elif query.type == 'del':
                if ind != -1:
                    self.elems.pop(ind)
            elif query.type == 'find':
                self.write_search_result(ind != -1)

    def process_queries(self):
        n = int(input())
        for i in range(n):
            self.process_query(self.read_query())

class TestCases(unittest.TestCase):
    """Tests for cases."""

    def test_sample_inputs(self) -> None:
        """Check complete program input and output."""
        cases = [
            ("sample_1",
                "5\n12\nadd world\nadd Hell0\ncheck 4\nfind World\nfind world\ndel world\ncheck 4\ndel Hell0\nadd luck\nadd GooD\ncheck 2\ndel good\n",
                "Hell0 world\nno\nyes\nHell0\nGooD luck"),
            ("sample_2",
                "4\n8\nadd test\nadd test\nfind test\ndel test\nfind test\nfind Test\nadd Test\nfind Test\n", 
                "yes\nno\nno\nyes"),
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
    bucket_count = int(input())
    proc = QueryProcessor(bucket_count)
    proc.process_queries()
