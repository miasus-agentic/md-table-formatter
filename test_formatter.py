#!/usr/bin/env python3
"""Tests for md-table-formatter."""

import unittest
from md_table_formatter import format_markdown, detect_alignment, pad_cell


class TestDetectAlignment(unittest.TestCase):
    def test_left(self):
        self.assertEqual(detect_alignment(["---", "----"]), ["left", "left"])

    def test_right(self):
        self.assertEqual(detect_alignment(["---:", "----:"]), ["right", "right"])

    def test_center(self):
        self.assertEqual(detect_alignment([":---:", ":----:"]), ["center", "center"])

    def test_mixed(self):
        result = detect_alignment(["---", ":---:", "---:"])
        self.assertEqual(result, ["left", "center", "right"])


class TestPadCell(unittest.TestCase):
    def test_left_pad(self):
        self.assertEqual(pad_cell("hi", 5, "left"), "hi   ")

    def test_right_pad(self):
        self.assertEqual(pad_cell("hi", 5, "right"), "   hi")

    def test_center_pad(self):
        self.assertEqual(pad_cell("hi", 6, "center"), "  hi  ")


class TestFormatMarkdown(unittest.TestCase):
    def test_simple_table(self):
        input_md = """| Name | Age |
| --- | --- |
| Alice | 30 |
| Bob | 5 |
"""
        result = format_markdown(input_md)
        lines = result.strip().split("\n")
        self.assertTrue(lines[0].startswith("| Name"))
        self.assertTrue(lines[1].startswith("| ---"))
        # Check that columns are padded consistently
        self.assertEqual(len(lines[0].split("|")), len(lines[2].split("|")))

    def test_preserves_non_table_content(self):
        input_md = """# Hello World

Some paragraph text here.

- item 1
- item 2
"""
        result = format_markdown(input_md)
        self.assertEqual(input_md.strip(), result.strip())

    def test_multiple_tables(self):
        input_md = """| A | B |
| --- | --- |
| 1 | 2 |

| X | Y |
| --- | --- |
| a | b |
"""
        result = format_markdown(input_md)
        self.assertIn("| A", result)
        self.assertIn("| X", result)

    def test_aligned_table(self):
        input_md = """| Left | Center | Right |
| --- | :---: | ---: |
| hello | world | foo |
"""
        result = format_markdown(input_md)
        lines = result.strip().split("\n")
        # Separator should contain alignment markers
        sep = lines[1]
        self.assertIn(":---", sep)  # center or left
        self.assertIn("---:", sep)  # center or right


if __name__ == "__main__":
    unittest.main()
