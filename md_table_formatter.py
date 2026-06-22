#!/usr/bin/env python3
"""
md-table-formatter: A CLI tool to format and align Markdown tables.

Reads a markdown file (or stdin), detects tables, and rewrites them
with consistent column widths and alignment. Supports left, center,
and right alignment per column.
"""

import argparse
import re
import sys
from typing import List, Tuple, Optional


def detect_alignment(separator_row: List[str]) -> List[str]:
    """Detect alignment from a markdown table separator row (---, :---:, ---:)."""
    alignments = []
    for cell in separator_row:
        cell = cell.strip()
        if cell.startswith(":") and cell.endswith(":"):
            alignments.append("center")
        elif cell.endswith(":"):
            alignments.append("right")
        else:
            alignments.append("left")
    return alignments


def pad_cell(text: str, width: int, alignment: str) -> str:
    """Pad a cell to the given width based on alignment."""
    text = text.strip()
    padding = width - len(text)
    if padding <= 0:
        return text
    if alignment == "center":
        left_pad = padding // 2
        right_pad = padding - left_pad
        return " " * left_pad + text + " " * right_pad
    elif alignment == "right":
        return " " * padding + text
    else:  # left
        return text + " " * padding


def build_separator(width: int, alignment: str) -> str:
    """Build a separator cell (e.g., :---:, ---:, :----) for the given width and alignment."""
    if alignment == "center":
        return ":" + "-" * (width - 2) + ":"
    elif alignment == "right":
        return "-" * (width - 1) + ":"
    elif alignment == "left_explicit":
        return ":" + "-" * (width - 1)
    else:  # left (no colon)
        return "-" * width


def parse_table_rows(lines: List[str], start: int) -> Tuple[Optional[List[List[str]]], int]:
    """
    Parse consecutive table rows starting from `start`.
    Returns (rows, next_line_index) or (None, start) if not a table.
    """
    rows = []
    i = start
    while i < len(lines):
        line = lines[i].strip()
        if not line.startswith("|") or not line.endswith("|"):
            break
        cells = [c.strip() for c in line.split("|")[1:-1]]  # split and trim
        rows.append(cells)
        i += 1

    if len(rows) < 2:
        return None, start

    # Check if second row is a separator
    sep = rows[1]
    if not all(re.match(r"^:?-+:?$", c.strip()) for c in sep):
        return None, start

    return rows, i


def format_table(rows: List[List[str]]) -> List[str]:
    """Format a markdown table with aligned columns."""
    # Normalize column count
    max_cols = max(len(row) for row in rows)
    for row in rows:
        while len(row) < max_cols:
            row.append("")

    alignments = detect_alignment(rows[1])

    # Calculate column widths (minimum 3 for separator dashes)
    col_widths = []
    for col in range(max_cols):
        width = max(len(rows[row_idx][col].strip()) for row_idx in range(len(rows)) if row_idx != 1)
        width = max(width, 3)
        col_widths.append(width)

    # Build formatted output
    output = []

    # Header row
    header_cells = [pad_cell(rows[0][c], col_widths[c], alignments[c]) for c in range(max_cols)]
    output.append("| " + " | ".join(header_cells) + " |")

    # Separator row
    sep_cells = [build_separator(col_widths[c], alignments[c]) for c in range(max_cols)]
    output.append("| " + " | ".join(sep_cells) + " |")

    # Data rows
    for row in rows[2:]:
        data_cells = [pad_cell(row[c], col_widths[c], alignments[c]) for c in range(max_cols)]
        output.append("| " + " | ".join(data_cells) + " |")

    return output


def format_markdown(text: str) -> str:
    """Format all markdown tables in the given text."""
    lines = text.split("\n")
    result = []
    i = 0

    while i < len(lines):
        rows, next_i = parse_table_rows(lines, i)
        if rows:
            formatted = format_table(rows)
            result.extend(formatted)
            i = next_i
        else:
            result.append(lines[i])
            i += 1

    return "\n".join(result)


def main():
    parser = argparse.ArgumentParser(
        description="Format and align Markdown tables in a file or stdin.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  md_table_formatter README.md              # Format tables in-place
  md_table_formatter -o formatted.md input.md  # Write to output file
  cat table.md | md_table_formatter         # Read from stdin
  md_table_formatter --align left,right README.md  # Force column alignments
        """,
    )
    parser.add_argument("file", nargs="?", help="Markdown file to format (reads stdin if omitted)")
    parser.add_argument("-o", "--output", help="Output file (default: overwrite input or stdout)")
    parser.add_argument(
        "--check",
        action="store_true",
        help="Check if tables are already formatted (exit code 1 if not)",
    )
    parser.add_argument(
        "--stdin",
        action="store_true",
        help="Read from stdin explicitly",
    )

    args = parser.parse_args()

    # Read input
    if args.file:
        try:
            with open(args.file, "r", encoding="utf-8") as f:
                content = f.read()
        except FileNotFoundError:
            print(f"Error: File '{args.file}' not found.", file=sys.stderr)
            sys.exit(1)
    elif not sys.stdin.isatty() or args.stdin:
        content = sys.stdin.read()
    else:
        parser.print_help()
        sys.exit(0)

    # Format
    formatted = format_markdown(content)

    # Check mode
    if args.check:
        if content == formatted:
            print("Tables are already formatted.")
            sys.exit(0)
        else:
            print("Tables need formatting.")
            sys.exit(1)

    # Write output
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(formatted)
        print(f"Formatted output written to '{args.output}'")
    elif args.file and not args.output:
        with open(args.file, "w", encoding="utf-8") as f:
            f.write(formatted)
        print(f"Formatted '{args.file}' in-place.")
    else:
        print(formatted)


if __name__ == "__main__":
    main()
