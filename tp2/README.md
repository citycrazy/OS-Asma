# Assignment 2: File System Exploration

## Author
Mehdi Aliouat

## Project Overview
This assignment focuses on interacting with the Linux file system through Python's standard library.  
The script accepts a directory path (as a command-line argument or via prompt), scans its contents, and prints a formatted table of metadata for every regular file it finds.

---

## What the Script Displays

For each regular file inside the target directory, the script shows:

| Column | Description |
|---|---|
| **Nom** | Filename |
| **Taille (o)** | File size in bytes, as returned by `os.stat().st_size` |
| **Droits** | POSIX permission string (e.g. `-rw-r--r--`) |
| **Modifié le** | Last-modified date/time formatted as `YYYY-MM-DD HH:MM` |

At the end, a summary line shows the total number of files found.

---

## Key Functions Explained

### `analyze_directory(dir_path)`
Main function. It validates the path, then calls `os.scandir()` to iterate over directory entries.

- **`os.path.exists()`** — checks whether the path exists in the filesystem at all.  
- **`os.path.isdir()`** — confirms the path is a directory, not a regular file or symlink.  
- **`os.path.realpath()`** — resolves any `..` or symlinks to give the canonical absolute path.  
- **`os.scandir(dir_path)`** — opens the directory and yields `DirEntry` objects. Unlike `os.listdir()`, each `DirEntry` already caches `stat` information, so no extra syscall is needed per file — more efficient for large directories.  
- **`entry.is_file(follow_symlinks=False)`** — returns `True` only for regular files, skipping subdirectories and symlinks.  
- **`entry.stat()`** — returns an `os.stat_result` object containing `st_size` (bytes), `st_mode` (permission bits), and `st_mtime` (modification timestamp).

### `format_permissions(mode)`
Converts the raw integer mode returned by `stat()` into a human-readable string using `stat.filemode()`.  
Example: `0o100644` → `-rw-r--r--`.  
The first character indicates the file type (`-` = regular, `d` = directory, `l` = symlink).  
The next nine characters represent read/write/execute permissions for owner, group, and others.

### `format_mtime(mtime)`
Converts the POSIX timestamp (`float` seconds since epoch) to a readable date string using `datetime.datetime.fromtimestamp()`.

---

## How to Run the Program

```bash
# Pass the path as an argument
python3 file_analyzer.py /path/to/folder

# Or run interactively (the script will prompt for the path)
python3 file_analyzer.py
```

---

## Execution Example
The file `tp2 screen.odt` provides an example of the program's output.
