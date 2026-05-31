import os
import sys
import stat
import datetime


def format_permissions(mode):
    """Convert raw inode mode bits to a human-readable rwx string (e.g. -rw-r--r--)."""
    return stat.filemode(mode)


def format_mtime(mtime):
    """Convert a POSIX modification timestamp to a readable date/time string."""
    return datetime.datetime.fromtimestamp(mtime).strftime("%Y-%m-%d %H:%M")


def analyze_directory(dir_path):
    """
    Scan *dir_path* with os.scandir() and print one line per regular file
    showing: filename, size in bytes, POSIX permissions, and last-modified date.

    os.scandir() is preferred over os.listdir() because it returns DirEntry
    objects that cache stat data, avoiding an extra syscall per file.
    """
    if not os.path.exists(dir_path):
        print(f"Erreur : le chemin '{dir_path}' n'existe pas.")
        return
    if not os.path.isdir(dir_path):
        print(f"Erreur : '{dir_path}' n'est pas un dossier.")
        return

    real_path = os.path.realpath(dir_path)
    print("=" * 75)
    print(f"  ANALYSE DU DOSSIER : {real_path}")
    print("=" * 75)
    print(f"{'Nom':<30} | {'Taille (o)':>10} | {'Droits':<12} | {'Modifié le':<17}")
    print("-" * 75)

    file_count = 0
    try:
        # os.scandir() yields DirEntry objects; follow_symlinks=False ignores symlinks
        with os.scandir(dir_path) as entries:
            for entry in entries:
                if entry.is_file(follow_symlinks=False):
                    info = entry.stat()
                    perms = format_permissions(info.st_mode)
                    mtime = format_mtime(info.st_mtime)
                    print(f"{entry.name:<30} | {info.st_size:>10} | {perms:<12} | {mtime:<17}")
                    file_count += 1

        if file_count == 0:
            print("  (aucun fichier régulier trouvé dans ce dossier)")

    except PermissionError:
        print("Erreur : permission refusée pour lire ce dossier.")
    except OSError as e:
        print(f"Erreur système : {e}")

    print("=" * 75)
    print(f"  Total : {file_count} fichier(s) trouvé(s)")
    print("=" * 75)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        dossier = sys.argv[1]
    else:
        dossier = input("Chemin du dossier à analyser : ").strip()
    analyze_directory(dossier)
