---
type: permanent
tags:
  - informatik/softwarearchitektur
  - informatik/ki/agenten
  - informatik/wissensmanagement
summary: Dreischichtiges Setup-Modell für KI-gestützte Obsidian-Vaults: Chassis (Template-Ordner), Engine (Gemini Scribe Plugin mit Session History) und Fuel (Google API-Key mit Model-Tiering).
tier: core
Rel_AI: 2
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[Obsidian als dateibasierte Schnittstelle ohne Plugin-Zwang]]"
    - "[[Session History und Create Command als KI-Erweiterungsschleife]]"
    - "[[ISO-Datumsformat und Sync-Hygiene im lokalen Obsidian-Vault]]"
  related:
    - "[[Executive-Function-Brücke und das Zwei-Wochen-Scheitern von PKM-Systemen]]"
    - "[[Setup-Wizard-Onboarding und PARA-Actionability in Obsidian]]"
created: 2026-12-05 08:55:00
updated: 2026-12-05 08:55:00
status: auto
---

# Chassis-Engine-Fuel-Modell (Obsidian, Gemini Scribe, API-Key)

Paul O'Malley (2026) strukturiert ein selbstorganisierendes Second Brain anhand der technischen Analogie eines Fahrzeugs aus **Chassis**, **Engine** und **Fuel** ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#Step 1: Installing the "Chassis" (Template)|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=269s" title="00:04:29">(V)</a>):

1. **Chassis (Strukturelles Gerüst via Template-Vault):** Ein entpackter und umbenannter Vorlagen-Ordner wird in Obsidian über *Open folder as a vault* geöffnet. Er liefert die Ordner (`Start Here`, `Inbox/`, `Inbox/Daily Notes/`, `Attachments/`, `Metadata/`) und das [[ISO-Datumsformat und Sync-Hygiene im lokalen Obsidian-Vault|ISO-konforme Daily-Note-Template]] als verbindlichen Strukturrahmen ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#Step 1: Installing the "Chassis" (Template)|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=205s" title="00:03:25">(V)</a>, <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=258s" title="00:04:18">(V)</a>).
2. **Engine (KI-Plugin *Gemini Scribe*):** Nach Deaktivieren von Obsidians *Restricted Mode* wird **Gemini Scribe** installiert und aktiviert. Zentral für Ordnung und Lerneffekt sind zwei Einstellungen: Der *Plugin State Folder* wird nach `Metadata > Gemini Scribe` verschoben (vermeidet Root-Müll), und **Session History** wird eingeschaltet, sodass KI-Chats als Vault-Dateien erhalten bleiben ([[Session History und Create Command als KI-Erweiterungsschleife]]) ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#Step 2: Installing the "Engine" (Gemini Scribe)|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=312s" title="00:05:12">(V)</a>, <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=376s" title="00:06:16">(V)</a>).
3. **Fuel (API-Key-Sicherheit & Modellwahl):** Der API-Key aus `aistudio.google.com` fungiert als „Kreditkarte in Textform“ (streng geheim halten, im Missbrauchsfall sofort löschen). Im Free-Tier empfiehlt O'Malley schnelle **Flash- oder Flash-Lite-Modelle**, um Tageslimits zu schonen, während **Pro-Modelle** für schweres Reasoning reserviert bleiben ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#Step 3: Adding the "Fuel" (API Key Security)|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=434s" title="00:07:14">(V)</a>, <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=531s" title="00:08:51">(V)</a>).

**Austauschbarkeit der Engine:** Dank Markdown besteht kein Modellzwang — Power-User können stattdessen das **Terminal-Plugin + Gemini CLI** (mit direktem Google-Account-Login statt API-Key) oder bei Claude-Code-/Codex-Abos alternative Plugins wie **Smart Composer** einsetzen ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#Step 3: Adding the "Fuel" (API Key Security)|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=548s" title="00:09:08">(V)</a>, <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=589s" title="00:09:49">(V)</a>).
