# Assignment 1: Environment Preparation & System Information

## Author
Mehdi Aliouat

## Project Overview
This folder contains the first assignment for the Operating Systems course (2026).  
The goal is to set up the working environment and run a Bash script that collects and displays key system information, either locally or on a cloud platform (Killercoda / Google Colab).

Two scripts are provided, both producing the same output through different implementation styles:

| Script | Style |
|---|---|
| `sys_info.sh` | Inline commands with ANSI colour codes |
| `sys_info_alt.sh` | Helper functions + `printf` for all output |

---

## What the Scripts Display

### 1. Operating System & Kernel Information
- **Distribution name** — read from `/etc/os-release` (standard on all modern Linux distros). The file contains key=value pairs; the script sources it to access `$PRETTY_NAME`.  
- **Kernel version** — obtained with `uname -r` (release) and `uname -m` (machine architecture). The kernel version string looks like `5.15.0-91-generic`.

### 2. Current User Information
- **Username** — retrieved with `id -un` (effective username), which is more portable than `whoami`.  
- **User ID (UID)** — retrieved with `id -u`. Every process runs under a numeric UID; UID 0 is root.  
- **Primary group** — retrieved with `id -gn`.

### 3. Working Directory & Host
- **Current directory** — the shell variable `$PWD` always holds the absolute path of the current directory.  
- **Hostname** — retrieved with `hostname`, useful when running on a remote or cloud machine.

---

## How to Run the Scripts

### Make the scripts executable and run them
```bash
chmod +x sys_info.sh sys_info_alt.sh
./sys_info.sh
./sys_info_alt.sh
```

### Or run without changing permissions
```bash
bash sys_info.sh
bash sys_info_alt.sh
```

---

## Key Bash Concepts Used

| Concept | Example | Explanation |
|---|---|---|
| Command substitution | `$(uname -r)` | Runs a command and captures its output as a string |
| Sourcing a file | `. /etc/os-release` | Loads variables from a file into the current shell |
| ANSI escape codes | `\033[1;32m` | Changes terminal text colour; `\033[0m` resets it |
| `printf` formatting | `printf "    %-15s %s\n"` | More predictable formatting than `echo` |
| Shell functions | `get_kernel() { uname -r; }` | Group related commands for reuse and readability |

---

## Execution Proof
The file `tp1 screen.odt` shows the final result of running both scripts.

