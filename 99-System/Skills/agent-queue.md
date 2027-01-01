---
type: skill
created: 2027-01-01 08:06:00
updated: 2027-01-01 08:35:00
links:
  related:
    - "[[99-System/Config/KI-Anweisungen]]"
    - "[[99-System/Konsolidierung_Queue]]"
    - "[[log]]"
---

# Skill: Agent-Queue (`99-System/Agent-Queue/`)

Verbindlicher Workflow zur automatisierten und manuellen Abarbeitung von Google-Doc- und Markdown-Aufträgen gemäß `99-System/Config/KI-Anweisungen.md`.

## 1. Konsolidierungs-Check (immer zuerst bei interaktiven Starts)
- Prüfe zuerst `99-System/Konsolidierung_Queue.md`.
- Liegen offene Einträge vor (Vorschläge für `KI-Anweisungen.md`, Systemregeln, Ordnerstruktur oder Stufe-A-Namenskonflikte), lege sie gebündelt zur menschlichen Freigabe vor.
- **Transaktionsreihenfolge:** Erst nach Freigabe und Ausführung in `log.md` (append-only) protokollieren, erst danach den Eintrag aus `99-System/Konsolidierung_Queue.md` löschen.

## 2. Quelle scannen (Single Source of Truth)
- Überwache ausschließlich `99-System/Agent-Queue/` (ignoriere die Unterordner `Done/` und `Conflict/`).
- Verarbeite `10-Raw/Waiting_For_Ingestion/` in diesem Task **NICHT** (strikt für Wissensquellen reserviert).
- Akzeptiere Google Docs (`.gdoc`) direkt ohne Warten auf `convertGDocsToMarkdown`.

## 3. Deterministisches YAML-Sanitizing
- Erkenne markierte Blöcke (`--- YAML START ---` / `--- YAML END ---`) in Google-Doc-Aufträgen.
- Bereinige ausschließlich typografische Artefakte:
  - Typografische Anführungszeichen (`„`, `“`, `”`, `«`, `»`) → ASCII-Doppel-Quotes (`"`).
  - Typografische Gedankenstriche (`–`, `—`) an Listenanfängen → einfacher Bindestrich (`-`).
  - Doppelte/redundante Leerzeilen im Header entfernen.
  - Standardisierte 2-Leerzeichen-Einrückung prüfen.

## 4. Modell-Triage (3-Stufen-Regel)
- **Stufe A** (reine Neuanlage ohne Änderung bestehender Dateien, Zielpfad existiert noch nicht): mit `Gemini 2.5 Flash` (Denkstufe: Niedrig) vollautonom ausführen.
- **Stufe B** (Patches an bestehenden `.md`-Dateien, Batch-Abhängigkeiten oder Duplikat-/Widerspruchsprüfung): mit `Gemini 2.5 Pro` (Denkstufe: Mittel–Hoch) ausführen.
- **Stufe C** (`KI-Anweisungen.md`, Systemregeln, Ordnerstruktur): niemals vollautomatisch ändern, sondern als Vorschlag in `99-System/Konsolidierung_Queue.md` ablegen. (`index.md` wird nicht über Stufe C, sondern deterministisch über `99-System/Skripte/update_index.py` aktuell gehalten.)

## 5. Idempotenz, Konflikt-Quarantäne & Abschluss
- **Multi-File-Aufträge:** Müssen im Header eine explizite Liste aller Zielpfade führen.
- **Erfolgreiche Ausführung:** Bei Datei-Anlagen/-Umbenennungen/-Löschungen `.venv\Scripts\python.exe 99-System/Skripte/update_index.py` ausführen, Append-Only-Eintrag in `log.md` schreiben und die Auftragsdatei nach `99-System/Agent-Queue/Done/` verschieben.
- **Keine Leerlauf-Logs:** Stündliche Prüfläufe ohne neue Aufträge werden nicht in `log.md` eingetragen.
- **Stufe-A-Namenskonflikt:** Auftrag **NICHT** ausführen, nichts überschreiben, **NICHT** nach `Done/` verschieben, sondern nach `99-System/Agent-Queue/Conflict/` verschieben und sofort als Klärfall in `99-System/Konsolidierung_Queue.md` eintragen.
- **Alt-Aufträge / überholte Anleitungen:** Nichts blind löschen, sondern mit `status: obsolet` kennzeichnen bzw. archivieren.
- **Schreibdisziplin:** Alle Dateioperationen im Google-Drive-Vault strikt sequenziell durchführen.
