# python-file-io-exceptions-lab

**File Read & Write Challenge 🖋️**: A Python script that reads a file and writes a transformed copy to a new file in `outputs/`.

**Error Handling Lab 🧪**: A companion script that asks for a filename and demonstrates robust exception handling for missing files, permissions, and encoding issues.

---

## Features
- Read a source text file and **transform** it (trim spaces, collapse multiple spaces, add **line numbers**).
- Write the result to `outputs/<name>.processed.txt`.
- Ask the user for a file path and handle common errors gracefully: `FileNotFoundError`, `PermissionError`, `UnicodeDecodeError`, and general `OSError`.
- Clean, beginner-friendly console messages with emojis for clarity.

## Project Structure
```text
python-file-io-exceptions-lab/
├─ inputs/
│  └─ sample.txt
├─ outputs/
├─ read_write.py
├─ error_handling.py
└─ README.md
```

## Quick Start
1. **Run the Read & Write challenge:**
   ```bash
   python read_write.py inputs/sample.txt
   ```
   Output appears at `outputs/sample.processed.txt`.

2. **Run the Error Handling lab:**
   ```bash
   python error_handling.py
   ```
   When prompted, try: `inputs/sample.txt`

## Create & Push the GitHub Repo
Suggested repo name: **python-file-io-exceptions-lab**

```bash
echo "# python-file-io-exceptions-lab" > README.md
git init
git add .
git commit -m "Initial commit: file I/O and exception handling labs"
git branch -M main
git remote add origin https://github.com/<your-username>/python-file-io-exceptions-lab.git
git push -u origin main
```

> If you need to force push (not recommended), use `git push --force-with-lease` to avoid clobbering others' work.

## Notes
- All files assume UTF-8 text input.
- No external dependencies required (pure Python standard library).
