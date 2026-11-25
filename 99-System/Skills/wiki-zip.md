---
type: ai_instruction
tags:
- meta/instruction
- meta/skill
created: 2026-08-20 00:00:00
updated: 2026-08-20 00:00:00
---

# Skill: wiki-zip (Vault-Backup als ZIP-Archiv)

> **Hinweis**: Diese Datei ist die verbindliche und einzige Skill-Anweisung für das Vault-Backup in diesem Vault. Jede KI, die in diesem Vault arbeitet, nutzt diese Anweisung, wenn ein Backup des Vaults angefordert wird (`/wiki-zip`, "zipp den Vault", "erstelle ein Backup").

---

## Zweck

Erzeugt aus allen Markdown-Dateien des Vaults eine einzelne ZIP-Datei `LLMWiki_v4.zip` unter Beibehaltung der Verzeichnisstruktur. Das Archiv dient als portables Backup und als Austauschformat (z. B. für andere KIs, die den Vault-Stand ohne Rohdaten-Ordner erhalten sollen).

## Skript

- **Pfad**: `99-System/Skripte/wiki-zip.py`
- **Ablage-Skript**: `99-System/Skripte/` (Vault-Konvention, vgl. `vault-inventar.py`)

## Ablauf

1. Skript aus dem Vault-Root aufrufen:
   ```
   .venv/Scripts/python.exe 99-System/Skripte/wiki-zip.py
   ```
2. Optionale Argumente:
   - `--vault <PFAD>` — anderer Vault (Standard: Vault-Wurzel, aus Skript-Ablage abgeleitet)
   - `--out <PFAD>` — andere Ausgabedatei (Standard: `<Vault-Wurzel>/LLMWiki_v4.zip`)
3. Ergebnis prüfen und melden:
   - Anzahl der gepackten Markdown-Dateien
   - Dateigröße des Archivs (MiB)
   - Erstellzeitpunkt

## Verhalten

- Es werden **alle** `*.md`-Dateien rekursiv gepackt (inkl. Root-Dateien wie `index.md`, `hot.md`, `log.md`), unabhängig von Ordnern.
- Die **Verzeichnisstruktur bleibt erhalten**: Jede Datei liegt im Archiv unter ihrem relativen Pfad (z. B. `40-Permanent/Haselgebirge (Oberostalpin).md`).
- Kompression: ZIP-DEFLATED.
- Das Archiv selbst (`.zip`) wird nicht eingeschlossen (nur Markdown-Dateien).
- Die Quelldateien werden nicht verändert.

## Qualitätsregeln

- Nach dem Lauf die Ausgabe des Skripts an den Nutzer melden (Anzahl Dateien, Größe, Pfad).
- Bei Fehlern (Vault nicht gefunden, keine Markdown-Dateien) die Fehlermeldung des Skripts wiedergeben.