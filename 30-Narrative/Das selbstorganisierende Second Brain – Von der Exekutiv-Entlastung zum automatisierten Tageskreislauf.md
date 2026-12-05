---
type: narrative
tags:
  - informatik/wissensmanagement
  - informatik/ki/agenten
  - informatik/softwarearchitektur
sources:
  - "[[20-Literature/I Built a Second Brain That Organises Itself (and you can too!)]]"
summary: Argumentationsstrang von der Überwindung exekutiver PKM-Reibung über das Chassis-Engine-Fuel-Setup und PARA-Onboarding bis zum Morning/Evening-Tageskreislauf mit Gemini Scribe.
Rel_AI: 2
Rel_User:
links:
  uses:
    - "[[20-Literature/I Built a Second Brain That Organises Itself (and you can too!)]]"
  related:
    - "[[Executive-Function-Brücke und das Zwei-Wochen-Scheitern von PKM-Systemen]]"
    - "[[Chassis-Engine-Fuel-Modell (Obsidian, Gemini Scribe, API-Key)]]"
    - "[[Capture Now, Organize Later und tägliche Planungs-Review-Routine]]"
    - "[[Setup-Wizard-Onboarding und PARA-Actionability in Obsidian]]"
created: 2026-12-05 08:55:00
updated: 2026-12-05 08:55:00
status: auto
---

# Das selbstorganisierende Second Brain – Von der Exekutiv-Entlastung zum automatisierten Tageskreislauf

Klassische Notizsysteme scheitern typischerweise nach etwa zwei Wochen, sobald der Neuheitseffekt verfliegt und der Aufwand für manuelles Taggen und Sortieren die Exekutivfunktionen (insbesondere bei ADHS) überfordert ([[Executive-Function-Brücke und das Zwei-Wochen-Scheitern von PKM-Systemen]]) ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#The problem with most productivity systems|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=32s" title="00:00:32">(V)</a>). Der Ausweg besteht nicht in einer weiteren proprietären App, sondern in der Verbindung aus [[Obsidian als dateibasierte Schnittstelle ohne Plugin-Zwang|langlebigem Klartext-Markdown]] (der nativen Sprache moderner KI) und einem delegierten Organisationsagenten ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#Why Obsidian & Markdown?|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=115s" title="00:01:55">(V)</a>).

Technisch bildet Paul O'Malley diese Architektur über das [[Chassis-Engine-Fuel-Modell (Obsidian, Gemini Scribe, API-Key)|Chassis-Engine-Fuel-Modell]] ab: Ein vorkonfigurierter Vault-Ordner liefert mit [[ISO-Datumsformat und Sync-Hygiene im lokalen Obsidian-Vault|ISO-Datumsstruktur und Sync-Disziplin]] das Gerüst, das Plugin **Gemini Scribe** (mit nach `Metadata` verlagertem State-Ordner und aktivierter *Session History*) liefert den Motor, und ein abgesicherter Google-API-Key — mit kostenoptimiertem Griff zu Flash-Modellen im Alltag — dient als Treibstoff ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#Step 1: Installing the "Chassis" (Template)|Q1]], [[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#Step 2: Installing the "Engine" (Gemini Scribe)|Q1]], [[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#Step 3: Adding the "Fuel" (API Key Security)|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=269s" title="00:04:29">(V)</a>, <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=531s" title="00:08:51">(V)</a>).

Über den [[Setup-Wizard-Onboarding und PARA-Actionability in Obsidian|Setup Wizard]] passt die KI diesen Rahmen per Interview an Beruf, Hobbys (Trennung von Deadline-*Projects* vs. Wartungs-*Areas*) und persönlichen Tonfall an und hält den Menschen über das `agents updated`-Staging-Verfahren stets als Entscheidungsinstanz im Loop ([[Human-in-the-Loop-Korrekturschleife und Gegenlesen bei KI-Wikis]]) ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#The Setup Wizard: Teaching AI to drive|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=828s" title="00:13:48">(V)</a>, <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=1052s" title="00:17:32">(V)</a>). Im Alltag trägt der Takt [[Capture Now, Organize Later und tägliche Planungs-Review-Routine|Capture Now, Organize Later]] das System: Morgens strukturiert *Morning Plan* Sprach-Braindumps zur verlinkten Agenda, tagsüber landen Fundstücke ungeordnet in der Inbox, *de-aiify* übersetzt Entwürfe in den eigenen Dialekt, und abends räumt der dreiphasige *Daily Review* Inbox und offene Aufgaben auf morgen ab — während [[Session History und Create Command als KI-Erweiterungsschleife|`Session History` und `Create Command`]] das System kontinuierlich reflektieren und erweitern ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#The Workflow: Capture Now, Organize Later|Q1]], [[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#My Daily Routine (Morning Plan & Evening Review)|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=1184s" title="00:19:44">(V)</a>, <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=1489s" title="00:24:49">(V)</a>).
