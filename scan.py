"""
Script d'exploration des photos sur les drives locaux fixes.
Lancer ce script avant l'application pour générer/rafraîchir les données.
Résultat : scan_result.json
"""

import os
import sys
import json
import ctypes
import time
from pathlib import Path
from datetime import datetime

PHOTO_EXTENSIONS = {
    ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".tif",
    ".heic", ".heif", ".webp", ".raw", ".cr2", ".cr3", ".nef",
    ".nrw", ".arw", ".raf", ".orf", ".rw2", ".dng", ".psd",
    ".avif", ".jxl",
}

DRIVE_FIXED = 3  # Windows constant

EXCLUDED_DIRS = {
    "windows", "winsxs", "program files", "program files (x86)", "syswow64", "system32",
    "$recycle.bin",
}


def get_local_fixed_drives():
    drives = []
    bitmask = ctypes.windll.kernel32.GetLogicalDrives()
    for i in range(26):
        if bitmask & (1 << i):
            letter = chr(65 + i) + ":\\"
            drive_type = ctypes.windll.kernel32.GetDriveTypeW(letter)
            if drive_type == DRIVE_FIXED:
                drives.append(letter)
    return drives


def scan_directory(path: str) -> dict | None:
    """
    Retourne un nœud {name, path, count, children} ou None si count==0.
    count = photos directement dans ce dossier + récursivement dans les sous-dossiers.
    """
    try:
        entries = list(os.scandir(path))
    except OSError:
        return None

    direct_count = 0
    children = []

    for entry in entries:
        if entry.is_file(follow_symlinks=False):
            if Path(entry.name).suffix.lower() in PHOTO_EXTENSIONS:
                direct_count += 1
        elif entry.is_dir(follow_symlinks=False):
            # Skip junctions and symlinks to avoid infinite loops (e.g. "Documents and Settings")
            if entry.is_junction() or entry.is_symlink():
                continue
            if entry.name.lower() in EXCLUDED_DIRS:
                continue
            child_node = scan_directory(entry.path)
            if child_node is not None:
                children.append(child_node)

    total_count = direct_count + sum(c["count"] for c in children)

    if total_count == 0:
        return None

    return {
        "name": Path(path).name or path,
        "path": path,
        "count": total_count,
        "direct_count": direct_count,
        "children": children,
    }


def main():
    drives = get_local_fixed_drives()
    print(f"Drives fixes détectés : {', '.join(drives)}")

    roots = []
    start = time.time()

    for drive in drives:
        print(f"  Scan de {drive} ...", end="", flush=True)
        node = scan_directory(drive)
        elapsed = time.time() - start
        if node:
            roots.append(node)
            print(f" {node['count']} photos trouvées ({elapsed:.1f}s)")
        else:
            print(f" aucune photo ({elapsed:.1f}s)")

    result = {
        "generated_at": datetime.now().isoformat(),
        "drives_scanned": drives,
        "tree": {
            "name": "Drives locaux",
            "path": "",
            "count": sum(r["count"] for r in roots),
            "direct_count": 0,
            "children": roots,
        },
    }

    output_path = Path(__file__).parent / "scan_result.json"
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    total_elapsed = time.time() - start
    print(f"\nTerminé en {total_elapsed:.1f}s — {result['tree']['count']} photos au total")
    print(f"Résultat écrit dans : {output_path}")


if __name__ == "__main__":
    if sys.platform != "win32":
        print("Ce script est prévu pour Windows uniquement.")
        sys.exit(1)
    main()
