---
type: guide
doc_role: user-guide
status: auto
created: 2027-01-01 08:25:00
updated: 2027-01-01 08:35:00
tags:
  - meta/guide
  - meta/system
  - informatik/ki/agenten
  - informatik/wissensmanagement
links:
  uses:
    - "[[99-System/Config/KI-Anweisungen]]"
    - "[[99-System/Skills/agent-queue]]"
  related:
    - "[[60-PARA/Areas/Vault-Ausbau/KI-Workflow_Architektur]]"
    - "[[70-Meta/Benutzerhandbuch-Workflows]]"
    - "[[99-System/Technisches-Handbuch]]"
    - "[[99-System/Konsolidierung_Queue]]"
---

# KI-Workflow — Benutzeranleitung (`LLMWiki_V4`)

> **Zweck:** Praxisorientierter Alltagsleitfaden für das Zusammenspiel aus KI-Chat (Gemini / Web-KI), Google-Doc-Brücke, Antigravity (`99-System/Agent-Queue/`) und Obsidian. Die technische Architektur und Schnittstellenspezifikation stehen in [[60-PARA/Areas/Vault-Ausbau/KI-Workflow_Architektur|KI-Workflow Architektur]], die normativen Regeln in [[99-System/Config/KI-Anweisungen|KI-Anweisungen]] und [[99-System/Skills/agent-queue|agent-queue.md]].

---

## 1. 30-Sekunden-Schnellstart für den Alltag

1. **Konzeption im KI-Chat (Gemini / Web-KI):** Inhalte ausarbeiten, strukturieren und als vollständiges Markdown inkl. YAML-Block (`--- YAML START ---` / `--- YAML END ---`) sowie Zielpfadliste formulieren lassen.
2. **Übergabe-Doc ablegen:** Das Dokument als Google Doc (`.gdoc`) oder `.md` in `99-System/Agent-Queue/` speichern.
   - **Wichtig (Kanaltrennung):** `99-System/Agent-Queue/` ist ausschließlich für **Arbeitsaufträge** (`type: agent-task`). Passive Wissensquellen (YouTube-Transkripte, Clippings, PDFs, NotebookLM-Exzerpte) gehören weiterhin ausschließlich nach `10-Raw/Waiting_For_Ingestion/`.
3. **Ausführung durch Antigravity:** Antigravity liest `.gdoc`-Aufträge direkt (inkl. deterministischem YAML-Sanitizing, ohne Warten auf ein Google Apps Script) — entweder automatisch im stündlichen Lauf oder interaktiv auf Zuruf.
4. **Ergebnis prüfen:** Neue/geänderte Dateien stehen direkt im Obsidian-Vault, [[index|index.md]] wird bei Dateiänderungen automatisch über `99-System/Skripte/update_index.py` aktualisiert, der Lauf ist append-only in [[log|log.md]] dokumentiert und die Auftragsdatei liegt anschließend unter `99-System/Agent-Queue/Done/`.

---

## 2. Modell- und Denkstufenwahl (3-Stufen-Regel & Antigravity-Zuordnung)

Jeder Auftrag wird nach seinem Eingriffsrisiko in drei Stufen klassifiziert. Die Tabelle verbindet die plattformübergreifende 3-Stufen-Regel aus [[99-System/Config/KI-Anweisungen|KI-Anweisungen]] mit den realen Antigravity-Stufen:

| Stufe | Anwendungsbereich | Plattform-Profil (allgemein) | Empfohlene Antigravity-Einstellung | Autonomiegrad |
| :--- | :--- | :--- | :--- | :--- |
| **Stufe A** | Rein mechanische Neuanlage (Zielpfad existiert noch nicht), Datei-Checks, einfache Umbenennungen | Gemini 2.5 Flash (Denkstufe: Niedrig) | **Helium** (`Low`–`Medium`; Fallback: **Hydrogen**) | Vollautonom (Neuanlage, Logging in `log.md`, Verschieben nach `Done/`). |
| **Stufe B** | Gezielte In-Place-Patches, Batch-Updates, Duplikat-/Widerspruchsprüfung, Doku- & Code-Pflege | Gemini 2.5 Pro (Denkstufe: Mittel–Hoch) | **Neon** (`Medium`–`High`) bzw. **Orchestrator auf Neon**; bei maximaler Komplexität (langer `ZK-ingest`, Architektur-Refactoring, hartes Debugging) **Carbon** (`High`–`Extra High`) bzw. **Orchestrator auf Carbon** | Autonom mit System-Checks und sequenzieller Schreibdisziplin. |
| **Stufe C** | Geschützte Meta-Dateien (`KI-Anweisungen.md`, Systemregeln, Ordnerstruktur) | Human-in-the-Loop | Vorschlag über `Konsolidierung_Queue.md`, Umsetzung erst nach Freigabe | Strikt teilautonom; **keine** autonomen Schreibzugriffe. |

> [!TIP] Quota sparen mit dem Orchestrator-Modus
> Bei mehrstufigen Datei- oder Code-Änderungen spart **Orchestrator auf Neon** (Standard) bzw. **Orchestrator auf Carbon** (maximale Tiefe) spürbar Quota gegenüber reinem Carbon, weil die Planung tief geprüft, die mechanische Ausführung aber an einen schnellen Executor delegiert wird.

---

## 3. Handhabung von `Konsolidierung_Queue.md` & Verhalten bei Blockaden

Die Datei [[99-System/Konsolidierung_Queue|99-System/Konsolidierung_Queue.md]] ist die zentrale Freigabe- und Klärungsliste zwischen Antigravity und Nutzer.

### Interaktiver Arbeitsbeginn & Transaktionsreihenfolge
1. **Prioritärer Start-Check:** Bei jedem interaktiven Start prüft Antigravity zuerst `99-System/Konsolidierung_Queue.md` und legt offene Einträge gebündelt vor.
2. **Menschliche Entscheidung:** Du gibst einzelne oder alle Positionen ausdrücklich frei, passt sie an oder lehnst sie ab.
3. **Verbindliche Abschlussreihenfolge:** Erst die freigegebene Änderung ausführen → unmittelbar danach das Resultat append-only in [[log|log.md]] protokollieren → **erst danach** den erledigten Eintrag aus `99-System/Konsolidierung_Queue.md` entfernen.

### Verhalten bei Auftragsblockaden (`Conflict/Blocked`)
- **Stufe-A-Namenskonflikt:** Existiert der Zieldateipfad bei einem Stufe-A-Auftrag bereits im Vault, greift ein striktes Überschreibverbot.
  - Antigravity überschreibt nichts und verschiebt den Auftrag **nicht** nach `Done/`.
  - Die Auftragsdatei wandert in Quarantäne nach `99-System/Agent-Queue/Conflict/` und erscheint als Klärfall in `99-System/Konsolidierung_Queue.md`.
- **Auflösung:** Du entscheidest interaktiv zwischen (a) Umbenennung/neuem Zielpfad, (b) gezieltem Merge als Stufe-B-Patch oder (c) Verwerfen/Archivieren des Alt-Auftrags.

---

## 4. Übernahme von Startprompts bei Chat-Wechseln

Lange oder thematisch abgeschlossene Chats erhöhen den Token-/Quota-Verbrauch und verschlechtern die Fokusschärfe.

1. **Wann wechseln:** Nach abgeschlossenen Meilensteinen, bei Themenwechsel oder sobald ein Chat so lang wird, dass ein Neustart ca. 10–20 % Quota spart (der Arbeitsstand ist ohnehin im Vault dokumentiert).
2. **Konsolidierung statt Chat-Dump:** Nur verdichtete Endergebnisse, Entscheidungen und offene Punkte in den Vault oder Übergabe-Prompt übernehmen — keine diskursiven Zwischenschritte.
3. **Erste Zeile des Startprompts beachten:** Generierte Copy-Paste-Prompts beginnen verbindlich mit einer Modell- und Denkstufen-Vorgabe, z. B.:
   `[Modell: Orchestrator auf Neon | Denkstufe: High]`
   Stelle das angegebene Modell (bzw. bei älteren Prompts mit `Argon` das aktuelle Äquivalent **Carbon / Orchestrator auf Carbon**) im Antigravity-Dropdown ein, **bevor** du den Prompt absendest.

---

*Siehe auch: [[60-PARA/Areas/Vault-Ausbau/KI-Workflow_Architektur|KI-Workflow Architektur]] · [[70-Meta/Benutzerhandbuch-Workflows|Benutzerhandbuch Workflows]] · [[99-System/Technisches-Handbuch|Technisches Handbuch]] · [[99-System/Config/KI-Anweisungen|KI-Anweisungen]]*
