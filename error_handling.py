"""Error Handling Lab
Asks the user for a filename, reads it, and handles common errors gracefully.
Usage:
    python error_handling.py
"""
from pathlib import Path

def safe_read(path_str: str) -> str | None:
    p = Path(path_str)
    try:
        if not p.exists():
            print("❌ File not found. Please check the path and try again.")
            return None
        if not p.is_file():
            print("❌ That path is not a file. Please provide a file path.")
            return None
        return p.read_text(encoding="utf-8")
    except PermissionError:
        print("❌ Permission denied. Try a file you can access or run with appropriate permissions.")
    except UnicodeDecodeError:
        print("❌ Could not read as UTF-8. Try another file or convert the encoding.")
    except OSError as e:
        print(f"❌ OS error: {e}")
    return None

def main():
    print("📄 Enter a filename to read (e.g., inputs/sample.txt):")
    path_str = input("> ").strip()
    content = safe_read(path_str)
    if content is not None:
        # Simple success message; in a real app you might process further.
        print("\n✅ File read successfully! First 5 lines:\n")
        for i, line in enumerate(content.splitlines()[:5], start=1):
            print(f"{i:02d} | {line}")

if __name__ == "__main__":
    main()
