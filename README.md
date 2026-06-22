# md-table-formatter

A Python CLI tool that formats and aligns Markdown tables with consistent column widths. Perfect for keeping your documentation clean and readable.

## Features

- 🔄 Auto-detects tables in Markdown files
- 📏 Aligns columns with consistent widths
- ↔️ Supports left, center, and right alignment
- 📝 In-place editing or output to new file
- 🔍 Check mode for CI/CD pipelines
- 📥 Reads from stdin for pipeline usage

## Installation

```bash
pip install .
# or run directly:
python md_table_formatter.py <file>
```

## Usage

### Format a file in-place

```bash
python md_table_formatter.py README.md
```

### Write to a different file

```bash
python md_table_formatter.py -o output.md input.md
```

### Read from stdin

```bash
cat messy-table.md | python md_table_formatter.py
```

### Check if already formatted (for CI)

```bash
python md_table_formatter.py --check README.md
# Exit code 0 = already formatted, 1 = needs formatting
```

## Example

**Before:**

```markdown
| Name | Age | City |
| --- | --- | --- |
| Alice | 30 | New York |
| Bob | 5 | LA |
```

**After:**

```markdown
| Name  | Age | City     |
| ----- | --- | -------- |
| Alice | 30  | New York |
| Bob   | 5   | LA       |
```

## Alignment Support

The formatter respects alignment markers in your separator row:

- `---` = left aligned
- `:---:` = center aligned  
- `---:` = right aligned

## Running Tests

```bash
python -m pytest test_formatter.py -v
# or
python test_formatter.py
```

## License

MIT
