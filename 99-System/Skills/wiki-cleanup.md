---
type: ai_instruction
tags:
- meta/instruction
- meta/skill
created: 2026-11-25 14:11:00
updated: 2026-11-25 14:11:00
---

# Skill: wiki-cleanup (Deterministische Bereinigung temporärer Dateien)

> **Hinweis**: Diese Datei ist die verbindliche Skill-Anweisung für die Bereinigung temporärer `_DELETE_ME_*`-Dateien und -Ordner in `LLMWiki_V4`. Jede KI führt dieses Skript standardmäßig am Ende von Linting-, Refactoring- oder Bereinigungsläufen aus oder wenn der Nutzer eine Bereinigung anfordert.

---

## Zweck

Sucht im gesamten Vault rekursiv nach Dateien und Ordnern, deren Name mit `_DELETE_ME_` beginnt, und löscht diese deterministisch. Zum Schutz paralleler Cloud-Synchronisationen (insbesondere Google Drive) gilt standardmäßig eine 5-Minuten-Schutzfrist für frisch modifizierte Dateien.

## Skript

- **Pfad**: `99-System/Skripte/cleanup_temp.py`
- **Ablage**: `99-System/Skripte/` (Vault-Konvention)

## Ablauf

1. Skript aus dem Vault-Root aufrufen:
   ```bash
   .venv/Scripts/python.exe 99-System/Skripte/cleanup_temp.py
   ```
2. Verfügbare CLI-Flags:
   - `--dry-run`: Listet Funde nur auf, ohne Dateien oder Ordner zu löschen.
   - `--force`: Ignoriert die 5-Minuten-Schutzfrist und löscht sofort.
   - `--min-age <MINUTEN>`: Passt die Schutzfrist an (Standard: `5.0`).
3. Standard-Routine nach Refactorings/Lints:
   - Am Ende von größeren Arbeitsblöcken wird das Skript standardmäßig ausgeführt, um temporäre Arbeitsartefakte sauber zu entfernen.

## Verhalten & Qualitätsregeln

- Verzeichnisse wie `.git` und `.venv` werden ausnahmslos ignoriert.
- Ordner werden erst nach ihren Inhalten bzw. von der tiefsten Pfadebene aufwärts gelöscht.
- Nach dem Lauf wird eine kompakte Zusammenfassung (gelöschte Dateien/Ordner, übersprungene Elemente) ausgegeben.
