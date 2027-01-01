---
type: architecture
doc_role: architecture
status: auto
created: 2027-01-01 08:25:00
updated: 2027-01-01 08:35:00
tags:
  - meta/system
  - informatik/softwarearchitektur
  - informatik/ki/agenten
  - informatik/wissensmanagement
links:
  uses:
    - "[[99-System/Config/KI-Anweisungen]]"
    - "[[99-System/Skills/agent-queue]]"
  related:
    - "[[60-PARA/Areas/Vault-Ausbau/KI-Workflow_Benutzeranleitung]]"
    - "[[99-System/Technisches-Handbuch]]"
    - "[[70-Meta/Benutzerhandbuch-Workflows]]"
    - "[[99-System/Konsolidierung_Queue]]"
---

# KI-Workflow — Systemarchitektur (`LLMWiki_V4`)

> **Zweck:** Technische Referenz für den Dual-Engine-Steuerungsfluss zwischen KI-Chats (Gemini / Web-KI), Google Drive, Antigravity und Obsidian. Die praxisorientierte Alltagsanleitung liegt in [[60-PARA/Areas/Vault-Ausbau/KI-Workflow_Benutzeranleitung|KI-Workflow Benutzeranleitung]]; übergreifende Systemkomponenten (Python-Skripte, Obsidian-Graph, Scheduler) dokumentiert das [[99-System/Technisches-Handbuch|Technische Handbuch]].

---

## 1. Architekturprinzip: Dual-Engine & Entkopplung

Die Architektur trennt **kognitive Modellierung** strikt von **deterministisch-systemischer Dateiausführung**:

- **Kognitive Schicht (Gemini / Web-KI-Chats):** Analyse, Synthese, Architekturdesign, Diskurs und Erstellung vollständig vorformulierter Markdown-Spezifikationen inklusive YAML-Frontmatter und Wikilinks.
- **Entkopplungsschicht (Google Drive / Google Doc):** Transportkanal, wenn Web-/Mobile-KI-Chats über Google Workspace arbeiten oder keinen direkten In-Place-Dateisystemzugriff besitzen.
- **Ausführungsschicht (Antigravity auf Windows-PC):** Direkte Aufnahme von `.gdoc`- und `.md`-Aufträgen aus `99-System/Agent-Queue/`, deterministisches YAML-Sanitizing, regelkonforme Triage (Stufe A/B/C), strikt sequenzielle Dateischreibvorgänge (Sync-Schutz für Google Drive) sowie idempotente Protokollierung und Archivierung.

---

## 2. End-to-End-Daten- und Signalfluss

```mermaid
flowchart TD
    Chat["KI-Chat (Gemini / Web-KI)"] -->|"Generiert fertiges Markdown"| GDoc["Google Doc / Übergabe-Doc"]
    GDoc -->|"Marker: YAML START / END"| Queue["99-System/Agent-Queue/"]
    Queue -->|"Direkte Aufnahme (ohne Apps Script)"| San["Deterministisches YAML-Sanitizing\n(Antigravity)"]
    San --> Triage{"Modell-Triage & Validierung\n(Stufe A / B / C)"}

    Triage -->|"Stufe A: Neuanlage\n(Zielpfad frei)"| EngineA["Helium Low-Medium\n(Fallback: Hydrogen / Flash)"]
    Triage -->|"Stufe A: Zielpfad existiert"| Conf["99-System/Agent-Queue/Conflict/"]
    Conf --> CQ["99-System/Konsolidierung_Queue.md"]

    Triage -->|"Stufe B: In-Place-Patch\n& Batch-Update"| EngineB["Neon / Carbon\n(bevorzugt Orchestrator)"]
    Triage -->|"Stufe C: Geschützte Meta-Dateien\n(KI-Anweisungen.md, Ordnerstruktur)"| CQ

    EngineA -->|"sequenziell"| Vault["Obsidian LLMWiki_V4"]
    EngineB -->|"sequenziell"| Vault
    EngineA --> Done["99-System/Agent-Queue/Done/"]
    EngineB --> Done
    EngineA --> Log["log.md (Vault-Root, append-only)"]
    EngineB --> Log

    CQ -->|"Interaktive Human Approval"| ExecC["Freigegebene Ausführung"]
    ExecC --> Vault
    ExecC -->|"1. Protokollieren"| Log
    ExecC -->|"2. Eintrag entfernen"| CQ
```

---

## 3. Schnittstellen-Definitionen & Verzeichnisgrenzen

### 3.1 Strikte Kanaltrennung (Single Source of Truth)

| Verzeichnis | Rolle | Zulässige Inhalte | Zuständiger Workflow |
| :--- | :--- | :--- | :--- |
| `10-Raw/Waiting_For_Ingestion/` | **Wissens-Eingangskanal** | Passive Rohquellen (YouTube-Transkripte, Web-Clippings, PDFs, NotebookLM-Exzerpte) | [[99-System/Skills/ZK-ingest|ZK-ingest.md]] (optional `convertGDocsToMarkdown` für YouTube-Staging) |
| `99-System/Agent-Queue/` | **Operationspipeline** (einziger Steuerungsordner; kein paralleles `AgentQ`) | Aktive Steuerungsaufträge (`type: agent-task`) als `.gdoc` oder `.md` | [[99-System/Skills/agent-queue|agent-queue.md]] (direkte Antigravity-Aufnahme ohne Apps Script) |
| `99-System/Agent-Queue/Done/` | **Erledigungsarchiv** | Erfolgreich abgearbeitete und geloggte Aufträge | Idempotenz-Sicherung |
| `99-System/Agent-Queue/Conflict/` | **Konflikt-Quarantäne** | Blockierte Stufe-A-Aufträge bei bestehendem Zielpfad | Auflösung über `Konsolidierung_Queue.md` |

### 3.2 Google-Doc-Übergabeformat & deterministisches YAML-Sanitizing

Google Docs verändern beim Speichern oder Export häufig Anführungszeichen, Bindestriche und Leerzeilen. Übergabedokumente umschließen Frontmatter-Blöcke daher verbindlich mit:

```yaml
--- YAML START ---
key: value
--- YAML END ---
```

Vor jedem Schreibvorgang wendet Antigravity ausschließlich vier deterministische Substitutionen auf erkannte Header-/YAML-Blöcke an (keine inhaltliche Umformulierung):
1. Typografische Anführungszeichen (`„`, `“`, `”`, `«`, `»`) → ASCII-Doppel-Quotes (`"`).
2. Typografische Gedankenstriche (`–`, `—`) an Listenanfängen → einfacher Bindestrich (`-`).
3. Entfernung redundanter Leerzeilen innerhalb des Frontmatter-Headers.
4. Validierung der standardisierten 2-Leerzeichen-Einrückung.

### 3.3 Idempotenz-, Konflikt- und Transaktionskriterien

- **Multi-File-Header-Pflicht:** Aufträge mit mehreren Zieldateien führen alle Zielpfade explizit im Auftragskopf.
- **Keine Überschreibung in Stufe A:** Existiert ein Zielpfad bereits, wird der Auftrag sofort gestoppt, in `99-System/Agent-Queue/Conflict/` isoliert und in [[99-System/Konsolidierung_Queue|Konsolidierung_Queue.md]] gemeldet.
- **Einheitliches Append-Only-Logging:** Jeder ausgeführte Auftrag, jede Konflikt-Quarantäne und jede freigegebene Konsolidierung erzeugt einen Eintrag in [[log|log.md]] (Vault-Wurzelverzeichnis). Stündliche Prüfläufe ohne neue Aufträge werden **nicht** protokolliert.
- **Atomare Konsolidierungsreihenfolge:** Nach menschlicher Freigabe gilt strikt: (1) Zieländerung ausführen → (2) Resultat in `log.md` schreiben → (3) Eintrag aus `99-System/Konsolidierung_Queue.md` entfernen.
- **Google-Drive-Sync-Schutz:** Alle Schreib- und Verschiebeoperationen im Vault erfolgen strikt sequenziell, um Dateisperren und Sync-Duplikate zu vermeiden.
- **Deterministische Index-Synchronität:** Nach jeder Datei-Anlage, -Umbenennung, -Verschiebung oder -Löschung regeneriert Antigravity [[index|index.md]] über `99-System/Skripte/update_index.py` (0 % LLM-Quota, vollständige Abdeckung inkl. `60-PARA/`).

---

## 4. Bidirektionale Verankerung im Regel- & Handbuchsystem

- **Normative Policy (Priorität 1):** [[99-System/Config/KI-Anweisungen|KI-Anweisungen.md]] (insbesondere *Proaktive Modell-Empfehlung* und *Workflow-Architektur*)
- **Operativer Ausführungs-Skill:** [[99-System/Skills/agent-queue|99-System/Skills/agent-queue.md]]
- **System- und Skript-Referenz:** [[99-System/Technisches-Handbuch|Technisches Handbuch]] (Abschnitte 1, 2.2 und 4)
- **Alltags-Handbücher:** [[60-PARA/Areas/Vault-Ausbau/KI-Workflow_Benutzeranleitung|KI-Workflow Benutzeranleitung]] und [[70-Meta/Benutzerhandbuch-Workflows|Benutzerhandbuch Workflows]]
