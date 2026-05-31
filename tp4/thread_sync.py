import threading
import time

NB_THREADS = 4
ITER = 1_000_000


class SharedCounter:
    """
    A shared integer counter with two increment methods:
    - unsafe_increment(): no synchronisation → demonstrates race conditions.
    - safe_increment():   protected by a Lock → guarantees correct results.

    Encapsulating state and its lock in a class keeps the code organised
    and prevents accidental access to the raw value from worker threads.
    """

    def __init__(self):
        self.value = 0
        self._lock = threading.Lock()

    def unsafe_increment(self):
        """Increment without a lock — subject to lost updates under concurrency."""
        self.value += 1

    def safe_increment(self):
        """Increment inside a Lock context manager — atomic and thread-safe."""
        with self._lock:
            self.value += 1

    def reset(self):
        self.value = 0


def worker_unsafe(counter):
    for _ in range(ITER):
        counter.unsafe_increment()


def worker_safe(counter):
    for _ in range(ITER):
        counter.safe_increment()


def run_experiment(label, target_fn, counter):
    """
    Launch NB_THREADS threads running *target_fn*, measure elapsed time,
    and compare the obtained counter value against the expected result.
    """
    counter.reset()
    threads = [threading.Thread(target=target_fn, args=(counter,))
               for _ in range(NB_THREADS)]

    print(f"[{label}] Lancement de {NB_THREADS} threads ({ITER} itérations chacun)...")
    t_start = time.perf_counter()
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    t_end = time.perf_counter()

    expected = NB_THREADS * ITER
    print(f"[{label}] Résultat attendu  : {expected}")
    print(f"[{label}] Résultat obtenu   : {counter.value}")
    correct = counter.value == expected
    print(f"[{label}] Résultat correct  : {'✓ Oui' if correct else '✗ Non (race condition)'}")
    print(f"[{label}] Durée             : {t_end - t_start:.2f}s")
    print()


if __name__ == "__main__":
    counter = SharedCounter()

    print("=== Partie 1 : Sans synchronisation (race condition attendue) ===\n")
    run_experiment("Sans Lock", worker_unsafe, counter)

    print("=== Partie 2 : Avec synchronisation (Lock) ===\n")
    run_experiment("Avec Lock", worker_safe, counter)
