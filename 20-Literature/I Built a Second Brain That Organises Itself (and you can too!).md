---
type: literature
tags:
  - informatik/wissensmanagement
  - informatik/ki/agenten
  - informatik/softwarearchitektur
source-type: video
source-ref: "https://www.youtube.com/watch?v=g8hmAjogElQ"
author: "Paul O'Malley"
year: "2026"
summary: Ausführliche Anleitung von Paul O'Malley für ein selbstorganisierendes Second Brain in Obsidian mit Gemini Scribe, PARA-Setup-Wizard, API-Sicherheit und Morning/Evening-Review-Workflow.
tier: supporting
Rel_AI: 1
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  related:
    - "[[Das selbstorganisierende Second Brain – Von der Exekutiv-Entlastung zum automatisierten Tageskreislauf]]"
    - "[[Executive-Function-Brücke und das Zwei-Wochen-Scheitern von PKM-Systemen]]"
    - "[[Chassis-Engine-Fuel-Modell (Obsidian, Gemini Scribe, API-Key)]]"
    - "[[KI-Wissensmanagement und LLM-Wikis]]"
created: 2026-12-05 08:55:00
updated: 2026-12-05 08:55:00
status: auto
---

# I Built a Second Brain That Organises Itself (and you can too!)

## Zusammenfassung & Kernaussagen

Paul O'Malley (2026) stellt ein komplett vorkonfiguriertes Obsidian-System auf Basis von **Gemini Scribe** vor, das administrative Reibung für Menschen mit begrenzter Exekutivfunktion (z. B. ADHS) eliminiert ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#The problem with most productivity systems|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=0s" title="00:00:00">(V)</a>).

### 1. Problem & Markdown-Basis
Manuelle Produktivitätssysteme (Notion, OneNote) verfallen meist nach rund zwei Wochen, weil Taggen und Ordnen zu viel Reibung erzeugen bis zur „mentalen Insolvenz“ ([[Executive-Function-Brücke und das Zwei-Wochen-Scheitern von PKM-Systemen]]) ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#The problem with most productivity systems|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=32s" title="00:00:32">(V)</a>). Obsidian verhindert Lock-in durch [[Obsidian als dateibasierte Schnittstelle ohne Plugin-Zwang|Klartext-Markdown]] — lesbar auch nach 50 Jahren und zugleich die Muttersprache von Gemini, Claude und ChatGPT ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#Why Obsidian & Markdown?|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=115s" title="00:01:55">(V)</a>).

### 2. Aufbau nach Chassis – Engine – Fuel & Systemhygiene
- **Chassis:** Entpacktes Template-Verzeichnis (Verfügbar u. a. in Englisch, Italienisch, Spanisch) via *Open folder as a vault* laden ([[Chassis-Engine-Fuel-Modell (Obsidian, Gemini Scribe, API-Key)]]) ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#Step 1: Installing the "Chassis" (Template)|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=205s" title="00:03:25">(V)</a>).
- **Engine:** *Restricted Mode* beenden, **Gemini Scribe** aktivieren, State-Ordner nach `Metadata > Gemini Scribe` verlegen und **Session History** einschalten, damit Chats als durchsuchbare Vault-Notizen zur Denkmuster-Reflexion dienen ([[Session History und Create Command als KI-Erweiterungsschleife]]) ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#Step 2: Installing the "Engine" (Gemini Scribe)|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=312s" title="00:05:12">(V)</a>).
- **Fuel & Alternativen:** Google AI Studio API-Key sicher behandeln („Kreditkarte in Textform“), im Free-Tier **Flash / Flash Lite** wählen; alternativ sind **Terminal + Gemini CLI** (Account-Login) oder **Smart Composer** (Claude Code / Codex) nutzbar ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#Step 3: Adding the "Fuel" (API Key Security)|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=434s" title="00:07:14">(V)</a>).
- **Core-Settings & Sync:** Daily Notes im [[ISO-Datumsformat und Sync-Hygiene im lokalen Obsidian-Vault|ISO-Format `YYYY-MM-DD`]] unter `Inbox/Daily Notes` mit Template `Metadata > Templates > Daily Note`, Inbox als Standardziel, Attachments getrennt; **niemals** Obsidian Sync und iCloud/Google Drive gleichzeitig nutzen ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#Step 3: Adding the "Fuel" (API Key Security)|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=621s" title="00:10:21">(V)</a>).

### 3. Setup Wizard, Human-in-the-Loop & PARA
Über `@Setup Wizard` interviewt die KI den Nutzer zu Beruf, Hobbys (Unterscheidung Deadline-*Projects* vs. Wartungs-*Areas* gegen Burnout), Altdaten-Migration, monatlicher Archivierung und Dialekt (z. B. Australisches Englisch für `de-aiify`) ([[Setup-Wizard-Onboarding und PARA-Actionability in Obsidian]]) ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#The Setup Wizard: Teaching AI to drive|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=828s" title="00:13:48">(V)</a>). Berechtigungen laufen über *Session Trust Tokens*, und Regel-Updates landen zweistufig in `agents updated` zur manuellen Freigabe ([[Human-in-the-Loop-Korrekturschleife und Gegenlesen bei KI-Wikis]]) ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#The Setup Wizard: Teaching AI to drive|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=1022s" title="00:17:02">(V)</a>). Auf Wunsch refaktoriert die KI den Vault auch in Zettelkasten oder Johnny Decimal.

### 4. Tagesworkflow & Erweiterbarkeit
- **Erfassung & Ablage:** Alles in die `Inbox/`, Zugriff per **`Cmd+O`/`Ctrl+O`** (Fuzzy Finder), Sortierung durch den **Inbox Processor** ([[Capture Now, Organize Later und tägliche Planungs-Review-Routine]]) ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#The Workflow: Capture Now, Organize Later|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=1184s" title="00:19:44">(V)</a>).
- **Morning Plan & `de-aiify`:** Voice-to-Text-Braindump wird zu verlinkter Tagesagenda; `de-aiify` entroboterisiert Texte im eigenen Tonfall ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#My Daily Routine (Morning Plan & Evening Review)|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=1408s" title="00:23:28">(V)</a>).
- **Daily Review (3 Phasen):** Input → Inbox-Triage → Migration (Tagesrückblick + Übertrag offener Tasks auf morgen).
- **`Create Command`:** Dialogischer Prompt-Generator für eigene Werkzeuge (z. B. *Content Repurposer*) ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#The Workflow: Capture Now, Organize Later|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=1314s" title="00:21:54">(V)</a>).

## Aus dieser Quelle hervorgegangene Notizen

- [[30-Narrative/Das selbstorganisierende Second Brain – Von der Exekutiv-Entlastung zum automatisierten Tageskreislauf|Das selbstorganisierende Second Brain – Von der Exekutiv-Entlastung zum automatisierten Tageskreislauf]]
- [[40-Permanent/Executive-Function-Brücke und das Zwei-Wochen-Scheitern von PKM-Systemen|Executive-Function-Brücke und das Zwei-Wochen-Scheitern von PKM-Systemen]]
- [[40-Permanent/Chassis-Engine-Fuel-Modell (Obsidian, Gemini Scribe, API-Key)|Chassis-Engine-Fuel-Modell (Obsidian, Gemini Scribe, API-Key)]]
- [[40-Permanent/Capture Now, Organize Later und tägliche Planungs-Review-Routine|Capture Now, Organize Later und tägliche Planungs-Review-Routine]]
- [[40-Permanent/Setup-Wizard-Onboarding und PARA-Actionability in Obsidian|Setup-Wizard-Onboarding und PARA-Actionability in Obsidian]]
- [[40-Permanent/Session History und Create Command als KI-Erweiterungsschleife|Session History und Create Command als KI-Erweiterungsschleife]]
- [[40-Permanent/ISO-Datumsformat und Sync-Hygiene im lokalen Obsidian-Vault|ISO-Datumsformat und Sync-Hygiene im lokalen Obsidian-Vault]]
- Aktualisiert (Q4): [[40-Permanent/Obsidian als dateibasierte Schnittstelle ohne Plugin-Zwang|Obsidian als dateibasierte Schnittstelle ohne Plugin-Zwang]]
- Aktualisiert (Q2): [[40-Permanent/Human-in-the-Loop-Korrekturschleife und Gegenlesen bei KI-Wikis|Human-in-the-Loop-Korrekturschleife und Gegenlesen bei KI-Wikis]]
