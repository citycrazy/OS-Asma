# Assignment 4: Threads & Synchronisation

## Author
Mehdi Aliouat

## Project Overview
This assignment investigates multi-threaded programming in Python, focusing on three core concepts:  
**shared memory**, **race conditions**, and **mutual exclusion (Mutex/Lock)** for thread safety.

The program runs the same workload twice — once without synchronisation to *observe* the race condition, then with a Lock to *fix* it.

---

## How It Works

Four threads each increment a shared counter **1 000 000** times, for an expected total of **4 000 000**.

### Part 1 — Without synchronisation
All threads call `unsafe_increment()` concurrently.  
The operation `counter += 1` is **not atomic**: it compiles to three CPU instructions (LOAD, ADD, STORE).  
When two threads execute those steps simultaneously, one thread's update can overwrite the other's — this is a **race condition**.  
Result: the counter is almost always **less than 4 000 000**.

### Part 2 — With a Lock
All threads call `safe_increment()`, which wraps the increment inside `with self._lock`.  
The Lock ensures only **one thread at a time** executes the critical section.  
Result: the counter is always exactly **4 000 000**, at the cost of slower execution.

---

## Key Classes & Functions

### `class SharedCounter`
Encapsulates the shared integer value and its associated `threading.Lock`.  
Keeping the lock and the data together in a class is a best practice: it prevents threads from accidentally bypassing synchronisation.

- **`unsafe_increment()`** — increments `self.value` directly. Fast, but unsafe under concurrency.  
- **`safe_increment()`** — acquires the Lock before incrementing and releases it after. Thread-safe.  
- **`reset()`** — resets the counter to 0 between the two experiments.

### `threading.Lock`
A **mutual exclusion primitive** (Mutex). Only one thread can hold it at a time.  
- **`lock.acquire()`** — blocks until the lock is free, then takes it.  
- **`lock.release()`** — releases the lock so another waiting thread can proceed.  
- Using `with self._lock:` is the idiomatic form: it guarantees `release()` even if an exception occurs.

### `threading.Thread(target, args)`
Creates a new OS-level thread within the same process.  
- All threads **share the same memory space** — this is why `SharedCounter.value` is accessible from every thread without any explicit passing.  
- **`thread.start()`** — schedules the thread for execution by the OS.  
- **`thread.join()`** — blocks the caller until the thread finishes.

### `run_experiment(label, target_fn, counter)`
A generic helper that resets the counter, creates `NB_THREADS` threads running `target_fn`, starts and joins them all, then prints the expected vs obtained value and the elapsed time.  
`time.perf_counter()` is used instead of `time.time()` for higher timing resolution.

---

## How to Run the Program

```bash
python3 thread_sync.py
```

---

## Expected Output

```
=== Partie 1 : Sans synchronisation (race condition attendue) ===

[Sans Lock] Lancement de 4 threads (1000000 itérations chacun)...
[Sans Lock] Résultat attendu  : 4000000
[Sans Lock] Résultat obtenu   : 2734851      ← varies each run
[Sans Lock] Résultat correct  : ✗ Non (race condition)
[Sans Lock] Durée             : 0.31s

=== Partie 2 : Avec synchronisation (Lock) ===

[Avec Lock] Lancement de 4 threads (1000000 itérations chacun)...
[Avec Lock] Résultat attendu  : 4000000
[Avec Lock] Résultat obtenu   : 4000000
[Avec Lock] Résultat correct  : ✓ Oui
[Avec Lock] Durée             : 3.47s
```

---

## Execution Example
The file `tp4 screen.odt` provides an example of the program's output.
