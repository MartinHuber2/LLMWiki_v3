#!/usr/bin/env python3
"""
cleanup_temp.py — Deterministisches Bereinigungsskript für temporäre Vault-Dateien (_DELETE_ME_*)

Durchsucht den Vault ausgehend vom Vault-Root nach Dateien und Ordnern,
deren Name mit '_DELETE_ME_' beginnt, und löscht diese unter Berücksichtigung
einer Schutzfrist (Standard: 5 Minuten für Cloud-Sync).
"""

import argparse
import os
import shutil
import sys
import time
from pathlib import Path


def parse_args():
    parser = argparse.ArgumentParser(
        description="Löscht temporäre _DELETE_ME_*-Dateien und -Ordner im Vault."
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Listet Funde nur auf, ohne Löschvorgänge durchzuführen.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Ignoriert die Schutzfrist und löscht gefundene Elemente sofort.",
    )
    parser.add_argument(
        "--min-age",
        type=float,
        default=5.0,
        metavar="MINUTEN",
        help="Mindestalter in Minuten vor dem Löschen (Standard: 5.0).",
    )
    return parser.parse_args()


def main():
    args = parse_args()

    # Vault-Root: parents[1] wenn Skript direkt in Root/Skripte läge, aber hier in 99-System/Skripte/ -> parents[2]
    # Falls das Skript woanders liegt oder parents[1] der Vault-Root ist:
    script_path = Path(__file__).resolve()
    # Wenn übergeordneter Ordner '99-System' ist, ist Vault-Root 2 Ebenen höher
    if script_path.parents[1].name == "99-System":
        vault_root = script_path.parents[2]
    else:
        vault_root = script_path.parents[1]

    exclude_dirs = {".git", ".venv"}
    min_age_seconds = args.min_age * 60.0
    now = time.time()

    candidates_files = []
    candidates_dirs = []

    for root, dirs, files in os.walk(vault_root, topdown=True):
        # Ordner wie .git und .venv überspringen
        dirs[:] = [d for d in dirs if d not in exclude_dirs]

        # Nach Ordnern suchen, die mit _DELETE_ME_ beginnen
        for d in dirs:
            if d.startswith("_DELETE_ME_"):
                candidates_dirs.append(Path(root) / d)

        # Nach Dateien suchen, die mit _DELETE_ME_ beginnen
        for f in files:
            if f.startswith("_DELETE_ME_"):
                candidates_files.append(Path(root) / f)

    deleted_files = 0
    deleted_dirs = 0
    skipped_files = 0
    skipped_dirs = 0

    mode_label = "[DRY-RUN] " if args.dry_run else ""

    # Zuerst Dateien abarbeiten
    for file_path in candidates_files:
        try:
            mtime = file_path.stat().st_mtime
            age_seconds = now - mtime
            rel_path = file_path.relative_to(vault_root)

            if not args.force and age_seconds < min_age_seconds:
                skipped_files += 1
                rem_min = (min_age_seconds - age_seconds) / 60.0
                print(
                    f"{mode_label}Übersprungen (Schutzfrist noch {rem_min:.1f}m aktiv): {rel_path}"
                )
                continue

            if args.dry_run:
                print(f"{mode_label}Würde löschen (Datei): {rel_path}")
                deleted_files += 1
            else:
                file_path.unlink()
                print(f"Gelöscht (Datei): {rel_path}")
                deleted_files += 1
        except Exception as e:
            print(f"Fehler bei Datei {file_path}: {e}", file=sys.stderr)

    # Danach Ordner (von tief nach flach) abarbeiten
    # Sortieren nach Pfadlänge absteigend, damit Unterordner zuerst kommen
    candidates_dirs.sort(key=lambda p: len(p.parts), reverse=True)

    for dir_path in candidates_dirs:
        try:
            if not dir_path.exists():
                continue
            mtime = dir_path.stat().st_mtime
            age_seconds = now - mtime
            rel_path = dir_path.relative_to(vault_root)

            if not args.force and age_seconds < min_age_seconds:
                skipped_dirs += 1
                rem_min = (min_age_seconds - age_seconds) / 60.0
                print(
                    f"{mode_label}Übersprungen (Schutzfrist noch {rem_min:.1f}m aktiv): {rel_path}"
                )
                continue

            if args.dry_run:
                print(f"{mode_label}Würde löschen (Ordner): {rel_path}")
                deleted_dirs += 1
            else:
                shutil.rmtree(dir_path)
                print(f"Gelöscht (Ordner): {rel_path}")
                deleted_dirs += 1
        except Exception as e:
            print(f"Fehler bei Ordner {dir_path}: {e}", file=sys.stderr)

    print("\n--- Zusammenfassung ---")
    action_text = "gefunden / simuliert" if args.dry_run else "gelöscht"
    print(f"Dateien {action_text}: {deleted_files}")
    print(f"Ordner {action_text}: {deleted_dirs}")
    if not args.force:
        print(f"Wegen Schutzfrist ({args.min_age} Min.) übersprungen: {skipped_files} Dateien, {skipped_dirs} Ordner")


if __name__ == "__main__":
    main()
