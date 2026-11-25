---
type: area
status: active
created: 2026-11-25 12:24:34
updated: 2026-11-25 13:44:00
tags:
  - meta/area
  - architektur
  - llm-wiki
  - chrome-extension
---

# Area: Vault-Ausbau (LLMWiki_V4)

> **Zweck:** Laufende Weiterentwicklung, Architektur-Entscheidungen und Ergebnisprotokoll des `LLMWiki_V4` ohne Abschlussdatum (PARA-Area). Strukturiert nach dem **Single-File-Steuerungsmuster (Option B)**: Ist-Stand, aktive Arbeitsschritte (flexibel für parallele Teilbereiche) und Feature-Backlog. Wird im Hintergrund bei jeder neuen Erkenntnis oder Revision automatisch aktualisiert.

---

## 1. Ist-Stand (Implementierte Architektur & Vereinbarungen)

### Technische Infrastruktur & Dual-Engine-Prinzip
- **PC-Setup:** Windows-PC mit Google Drive App (lokales Laufwerk); Obsidian und Antigravity greifen direkt auf den Drive-Ordner `LLMWiki_V4` zu.
- **Android-Tablet-Setup:** Da Antigravity nicht auf Android läuft, übernimmt **Gemini** (mit direktem Google-Drive-Schreibzugriff) die mobilen Aufgaben:
  - Schnelles Ablegen von Quellen/Videos in `10-Raw/Waiting_For_Ingestion/`.
  - Ausführung des **KI-Lerncoachs** (Spaced Repetition, Sokratischer Dialog) inklusive direkter Fortschrittsprotokollierung in `99-System/Config/Lernprofil.md` bzw. `10-Raw/Waiting_For_Ingestion/`.
- **Aufgabenteilung:**
  - **Antigravity (PC):** Schwere Ingestion (PDF-Konvertierung, Python-Skripte, Massen-Atomisierung, Git-Commits, Refactoring, Linting/Bereinigung über System-Skills).
  - **Gemini (PC & Tablet):** System-Architektur, Lerntutor-Sessions, mobile Quellen-Erfassung und kontinuierliche Pflege dieser Area-Notiz.

### Projekt- & Area-Steuerungsstandard (Option B – flexibel)
- Jedes Software-Projekt (`60-PARA/Projects/`) und jede Ausbau-Area (`60-PARA/Areas/`) wird in **einer einzigen Steuerungsdatei** mit drei klaren Sektionen geführt:
  1. **Ist-Stand:** Nur tatsächlich umgesetzte und verifizierte Architektur/Features.
  2. **Aktive Arbeitsschritte (Current Scope):** Ein oder mehrere abgegrenzte, ggf. parallel bearbeitete Teilbereiche/Umsetzungsschritte (Scope-Lock: die KI setzt nur diese freigegebenen Punkte um).
  3. **Feature-Backlog (Architektur-Horizont):** Geplante Ideen und langfristige Erweiterungen, die die KI beim Systemdesign berücksichtigt, aber nicht ungefragt implementiert.
- Regelwerk in `99-System/Config/KI-Anweisungen.md` entsprechend verankert.

### KI-Kommunikations- & Prompt-Übergabestandard
- **Modell- und Denkstufen-Vorgabe:** Bei jedem für eine andere KI (z. B. Antigravity) erstellten Prompt stehen **Modell-Empfehlung** und **Thinking Effort** (`Low` / `Medium` / `High`) direkt als Kopfzeile am Anfang des Prompts.
- Zentrales Regelwerk für alle KIs und Chats bleibt gebündelt in `99-System/Config/KI-Anweisungen.md` (kein separates Regel-Duplikat im Vault).

---

## 2. Aktive Arbeitsschritte (Current Scope)

- [ ] **Teilbereich A – Vault-Bereinigung & Linting (Antigravity):** Ausführung eines strukturierten Linting- und Deduplizierungs-Laufs (`wiki-lint` + `wiki-dedup` + Entfernung der `_DELETE_ME_*`- und `(conflict ...)`-Dateien) lokal in Antigravity inklusive vorherigem Git-Backup.
- [ ] **Teilbereich B – Pilotprojekt Google Chrome Add-on:** Konkretisierung des Anwendungsfalls und Anlage der schlanken Projekt-Notiz `60-PARA/Projects/Chrome-Addon.md` nach dem 3-Sektionen-Muster (kombiniert mit dem schrittweisen Erlernen KI-gestützter Programmierprinzipien).
- [ ] **Teilbereich C – Cockpit (`Home.md`):** Umbau von `Home.md` zu einer übersichtlichen Startseite mit Schnellzugriff auf aktive Projekte, fällige Lernthemen und die 3 wichtigsten Workflows.

---

## 3. Feature-Backlog (Geplante Ideen & Architektur-Horizont)

- **Ausbau der Lebensbereiche (`60-PARA/Areas/`):** Schrittweise Erweiterung des reinen Wissens-Wikis zu einem umfassenden Lebens-Vault (z. B. HTL-Unterricht, Studium Geologie/Botanik/Anatomie, Bergrettung & Touren, Privat/Verwaltung) mit einheitlichen Einstiegs-Hubs.
- **Plattformübergreifender KI-Lerncoach:** Verfeinerung der Trennung zwischen Stammdaten (`99-System/Config/Lernprofil.md`) und mobilen Session-Logs, um Sync-Konflikte zwischen PC und Tablet auszuschließen.
- **1-Seiten-Schnellstartkarte für Workflows:** Verdichtung der wichtigsten Befehle (`ZK-ingest`, `wiki-zip`, Lerntutor-Aufruf) direkt auf `Home.md`, damit der Wiedereinstieg nach längeren Pausen ohne Nachlesen der großen Spezifikationen gelingt.
