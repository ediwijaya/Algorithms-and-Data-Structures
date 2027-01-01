# python3

import subprocess
import sys
import unittest


class Query:
    def __init__(self, query):
        self.type = query[0]
        self.number = int(query[1])
        if self.type == 'add':
            self.name = query[2]

def read_queries():
    n = int(input())
    return [Query(input().split()) for i in range(n)]

def write_responses(result):
    print('\n'.join(result))

def process_queries(queries):
    result = []
    # Keep list of all existing (i.e. not deleted yet) contacts.
    contacts = {}
    for cur_query in queries:
        if cur_query.type == 'add':
            # if we already have contact with such number,
            # we should rewrite contact's name
            # otherwise, just add it
            contacts[cur_query.number] = cur_query.name
        elif cur_query.type == 'del':
            if cur_query.number in contacts:
                del contacts[cur_query.number]
        else:
            result.append(contacts.get(cur_query.number, 'not found'))
    return result

class TestCases(unittest.TestCase):
    """Tests for cases."""

    def test_sample_inputs(self) -> None:
        """Check complete program input and output."""
        cases = [
            ("sample_1",
                "12\nadd 911 police\nadd 76213 Mom\nadd 17239 Bob\nfind 76213\nfind 910\nfind 911\ndel 910\ndel 911\nfind 911\nfind 76213\nadd 76213 daddy\nfind 76213\n",
                "Mom\nnot found\npolice\nnot found\nMom\ndaddy"),
            ("sample_2",
                "8\nfind 3839442\nadd 123456 me\nadd 0 granny\nfind 0\nfind 123456\ndel 0\ndel 0\nfind 0\n", 
                "not found\ngranny\nme\nnot found"),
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
    write_responses(process_queries(read_queries()))