"""Read & Write Challenge
Reads a text file, transforms the content, and writes to a new file.
Usage:
    python read_write.py inputs/sample.txt
Output goes to the outputs/ directory with a .processed.txt suffix.
"""
import sys
import os
from pathlib import Path

def transform(text: str) -> str:
    """Example transformation:
    - Trim trailing spaces per line
    - Collapse multiple spaces into one
    - Add line numbers
    """
    out_lines = []
    for i, raw in enumerate(text.splitlines(), start=1):
        # Trim trailing/leading whitespace and collapse internal spaces
        cleaned = " ".join(raw.strip().split())
        out_lines.append(f"{i:03d}: {cleaned}")
    return "\n".join(out_lines) + "\n"

def main():
    if len(sys.argv) != 2:
        print("Usage: python read_write.py <input_file>")
        sys.exit(1)

    in_path = Path(sys.argv[1])
    if not in_path.exists() or not in_path.is_file():
        print(f"Error: '{in_path}' is not a readable file.")
        sys.exit(2)

    try:
        text = in_path.read_text(encoding="utf-8")
        processed = transform(text)
        out_dir = Path("outputs")
        out_dir.mkdir(exist_ok=True)
        out_path = out_dir / (in_path.stem + ".processed.txt")
        out_path.write_text(processed, encoding="utf-8")
        print(f"✅ Wrote: {out_path}")
    except UnicodeDecodeError:
        print("Error: Could not decode file as UTF-8. Try another encoding.")
        sys.exit(3)
    except PermissionError:
        print("Error: Permission denied while reading or writing files.")
        sys.exit(4)
    except OSError as e:
        print(f"OS error: {e}")
        sys.exit(5)

if __name__ == "__main__":
    main()
