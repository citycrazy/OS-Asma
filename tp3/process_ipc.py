import multiprocessing
import os
import time


def child_job(task_queue, result_queue):
    """
    Child process entry point.

    Reads one message from *task_queue*, applies a transformation
    (each word is reversed individually, then joined with '-'),
    and pushes the result into *result_queue*.

    Using two separate Queue objects (one for tasks, one for results)
    is the idiomatic multiprocessing.Queue pattern: it makes the
    direction of data flow explicit, unlike a bidirectional Pipe.
    """
    pid = os.getpid()
    print(f"[Enfant  - PID {pid}] Démarré. En attente d'un message...")

    msg = task_queue.get()          # blocking read from the task queue
    print(f"[Enfant  - PID {pid}] Message reçu : '{msg}'")

    # Transformation: reverse each word, then join them with '-'
    transformed = '-'.join(word[::-1] for word in msg.split())
    time.sleep(0.5)                 # simulates processing time

    result_queue.put(transformed)   # send result back to parent
    print(f"[Enfant  - PID {pid}] Résultat envoyé : '{transformed}'. Fin.")


if __name__ == "__main__":
    pid = os.getpid()
    print(f"[Parent - PID {pid}] Démarrage du programme.")

    # Two queues: parent → child (tasks), child → parent (results)
    task_queue   = multiprocessing.Queue()
    result_queue = multiprocessing.Queue()

    message = "Operating Systems 2026"

    proc = multiprocessing.Process(target=child_job, args=(task_queue, result_queue))
    print(f"[Parent - PID {pid}] Lancement du processus enfant...")
    proc.start()

    print(f"[Parent - PID {pid}] Envoi du message : '{message}'")
    task_queue.put(message)         # send message to child

    print(f"[Parent - PID {pid}] Attente de la réponse...")
    result = result_queue.get()     # blocking read: wait for child's answer
    print(f"[Parent - PID {pid}] Réponse reçue : '{result}'")

    proc.join()                     # wait for the child process to exit cleanly
    print(f"[Parent - PID {pid}] Processus enfant terminé. Programme terminé.")
