"""Check the exam examples and the nearby cases that expose each trap."""

from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import runpy
import sys
import unittest
from unittest.mock import patch

EXAMPLES = Path(__file__).resolve().parents[1] / "examples"
LISTS = str(EXAMPLES / "11_list_slicing.py")
COPY = str(EXAMPLES / "12_shallow_copy.py")
STRINGS = str(EXAMPLES / "14_string_slicing.py")

every_other_from_end = runpy.run_path(LISTS)["every_other_from_end"]
total_length = runpy.run_path(COPY)["total_length"]
reverse_and_filter = runpy.run_path(STRINGS)["reverse_and_filter"]


def output(path, *args):
    stream = StringIO()
    with patch.object(sys, "argv", [path, *args]), redirect_stdout(stream):
        runpy.run_path(path, run_name="__main__")
    return stream.getvalue()


class ExampleTests(unittest.TestCase):
    def test_default_output(self):
        self.assertEqual(output(LISTS), "9A7A5A3A1A\n")
        self.assertEqual(output(COPY), "10\n")
        self.assertEqual(output(STRINGS), "veDamuH\n")

    def test_even_length_starts_at_an_odd_index(self):
        values = list(range(10))
        self.assertEqual(every_other_from_end(values), [9, 7, 5, 3, 1])
        self.assertEqual(values[::2][::-1], [8, 6, 4, 2, 0])
        self.assertEqual(values[0::-2], [0])

    def test_odd_length_reaches_index_zero(self):
        values = list(range(9))
        self.assertEqual(every_other_from_end(values), [8, 6, 4, 2, 0])
        self.assertEqual(every_other_from_end(values), values[::2][::-1])

    def test_only_in_place_extension_changes_the_original_rows(self):
        values = [1, 2, 3, 4]
        self.assertEqual(total_length(values), 1 + 2 + 3 + 4)
        self.assertEqual(total_length(values, in_place=False), 4)
        self.assertEqual(total_length([8, 8, 8]), 6)

    def test_word_order_and_whitespace(self):
        self.assertEqual(reverse_and_filter("  ab\tcd  ef\n"), "ba dc fe")
        self.assertEqual(reverse_and_filter("ab ong cd"), "ba  dc")

    def test_lowercase_filter(self):
        self.assertEqual(reverse_and_filter("ONGoNg"), "NGNO")
        self.assertEqual(output(STRINGS, "Hello World"), "lleH dlrW\n")

    def test_empty_input(self):
        self.assertEqual(every_other_from_end([]), [])
        self.assertEqual(total_length([]), 0)
        self.assertEqual(reverse_and_filter(""), "")
        self.assertEqual(reverse_and_filter(" \t\n"), "")
        self.assertEqual(output(STRINGS, ""), "\n")


if __name__ == "__main__":
    unittest.main()
