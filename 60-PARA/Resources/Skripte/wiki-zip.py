#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
wiki-zip — LLMWiki_V4 als ZIP-Archiv sichern
============================================
Zippt alle Markdown-Dateien des Obsidian-Vaults unter Beibehaltung der
Verzeichnisstruktur in eine einzelne Datei `LLMWiki_v4.zip`.

Ablage des Skripts: 60-PARA/Resources/Skripte/wiki-zip.py
Ausgabe (Standard): <Vault-Wurzel>/LLMWiki_v4.zip

Verwendung:
    python wiki-zip.py                    # Standard-Vault und -Ausgabe
    python wiki-zip.py --vault <PFAD>     # anderer Vault
    python wiki-zip.py --out <PFAD>       # andere Ausgabedatei
"""

import argparse
import sys
import zipfile
from datetime import datetime
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
DEFAULT_VAULT = SCRIPT_DIR.parents[2]            # 60-PARA/Resources/Skripte -> Vault-Wurzel
DEFAULT_OUT = DEFAULT_VAULT / "LLMWiki_v4.zip"


def collect_markdown(vault: Path) -> list:
    """Sammelt alle Markdown-Dateien des Vaults (absolute Pfade, sortiert)."""
    return sorted(p for p in vault.rglob("*.md") if p.is_file())


def main() -> int:
    parser = argparse.ArgumentParser(description="LLMWiki_V4 als ZIP-Archiv sichern")
    parser.add_argument("--vault", type=Path, default=DEFAULT_VAULT, help="Pfad zum Vault-Root")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT, help="Ausgabedatei (.zip)")
    args = parser.parse_args()

    vault: Path = args.vault.resolve()
    out: Path = args.out.resolve()
    if not vault.is_dir():
        print(f"FEHLER: Vault nicht gefunden: {vault}", file=sys.stderr)
        return 1

    md_files = collect_markdown(vault)
    if not md_files:
        print("FEHLER: Keine Markdown-Dateien im Vault gefunden.", file=sys.stderr)
        return 1

    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for path in md_files:
            rel = path.relative_to(vault).as_posix()
            zf.write(path, arcname=rel)

    size_mb = out.stat().st_size / (1024 * 1024)
    print(f"ZIP geschrieben: {out}")
    print(f"  Markdown-Dateien: {len(md_files)}")
    print(f"  Groesse: {size_mb:.2f} MiB")
    print(f"  Erstellt: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())