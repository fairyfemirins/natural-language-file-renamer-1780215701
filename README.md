# Natural Language File Renamer (NLFR)

A CLI tool to rename files using natural language expressions. No more wrestling with regex or manual renaming — just describe what you want in plain English.

## Features
- **Natural Language Parsing**: Use expressions like `"today's date + original name"` or `"lowercase + .bak"`.
- **Regex Support**: Advanced users can embed regex transformations (e.g., `"regex('IMG_(\\d+).jpg', 'photo_\\1.jpg')"`).
- **Date Handling**: Supports `today`, `tomorrow`, or custom dates (e.g., `2026-05-31`).
- **Case Transformations**: Convert filenames to `lowercase`, `uppercase`, or `titlecase`.
- **Dry Run Mode**: Preview changes before applying them (`--dry-run`).
- **Extension Override**: Force a new extension (e.g., `--extension ".txt"`).

## Installation
```bash
pip install click python-dateutil
chmod +x nlfr.py
```

## Usage
```bash
# Basic usage
./nlfr.py "today's date + original name" file.txt

# Regex transformation
./nlfr.py "regex('IMG_(\\d+).jpg', 'photo_\\1.jpg')" IMG_123.jpg

# Case transformation
./nlfr.py "lowercase + .bak" FILE.TXT

# Dry run (preview changes)
./nlfr.py --dry-run "uppercase" file.txt

# Override extension
./nlfr.py --extension ".bak" "original name" file.txt
```

## Examples
| Expression                     | Original Filename | New Filename               |
|-------------------------------|-------------------|----------------------------|
| `"today's date + original name"` | `notes.txt`       | `2026-05-31's date + notes` |
| `"regex('IMG_(\\d+).jpg', 'photo_\\1.jpg')"` | `IMG_123.jpg` | `photo_123.jpg` |
| `"lowercase + .bak"`         | `FILE.TXT`        | `file.txt + .bak`           |
| `"uppercase"`                | `file.txt`        | `FILE.TXT`                  |

## Technical Architecture
- **Parser**: Uses regex to extract dates, regex patterns, and case transformations from natural language expressions.
- **Date Handling**: Leverages `python-dateutil` for robust date parsing.
- **File Operations**: Uses Python's `os.rename` for atomic file renaming.
- **CLI**: Built with `click` for a user-friendly command-line interface.

## Limitations
- **Self-Generated Project**: This tool was created autonomously due to API restrictions on primary discovery sources (e.g., Reddit).
- **Complex Expressions**: Multi-step transformations (e.g., `"lowercase + today's date + regex(...)"`) may require testing.

## License
MIT