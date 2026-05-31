# Assignment 3: Process Creation & IPC

## Author
Mehdi Aliouat

## Project Overview
This assignment demonstrates how to create a child process and establish Inter-Process Communication (IPC) using Python's `multiprocessing` module.  
The parent process sends a text message to the child; the child transforms it and sends the result back.

---

## How It Works — Step by Step

```
Parent                              Child
  |                                   |
  |-- task_queue.put("Operating...") -->|
  |                                   | (transforms the message)
  |<-- result_queue.put("gnitarepO...") --|
  |                                   |
  | proc.join()                       | (exits)
```

1. The parent creates **two `Queue` objects**: `task_queue` (parent → child) and `result_queue` (child → parent).
2. The parent spawns a child process via `multiprocessing.Process`, passing both queues as arguments.
3. The parent puts the message on `task_queue` and blocks on `result_queue.get()`.
4. The child reads from `task_queue`, applies a transformation, and pushes the result onto `result_queue`.
5. The parent receives the result and calls `proc.join()` to wait for the child to exit cleanly.

---

## Key Functions & Concepts

### `multiprocessing.Queue`
A process-safe FIFO queue built on OS pipes and locks.  
- **`queue.put(item)`** — serialises `item` (using `pickle`) and writes it to the pipe. Blocks if the queue is full.  
- **`queue.get()`** — reads and deserialises the next item. **Blocks** until an item is available — this is how the parent "waits" for the child's response.

Using two separate queues (one per direction) makes data flow explicit and avoids the half-duplex limitations of a single `Pipe`.

### `multiprocessing.Process(target, args)`
Creates a new OS-level process that runs `target(*args)`.  
- **`proc.start()`** — forks the current process (on Unix) or spawns a new interpreter (on Windows).  
- **`proc.join()`** — blocks the parent until the child process terminates, preventing zombie processes.

### `os.getpid()`
Returns the Process ID (PID) of the calling process. PIDs are unique integer identifiers assigned by the OS kernel. Printing them confirms that parent and child are truly separate processes.

### Message Transformation
The child applies:  
```python
'-'.join(word[::-1] for word in msg.split())
```
Example: `"Operating Systems 2026"` → `"gnitarepO smetsyS 6202"`  
Each word is reversed individually (`word[::-1]`), then they are joined with `-`.

---

## How to Run the Program

```bash
python3 process_ipc.py
```

---

## Execution Example
The file `tp3 screen.odt` shows an example of the program's execution.
