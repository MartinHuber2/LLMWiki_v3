---
type: permanent
tags:
  - informatik/wissensmanagement
  - informatik/ki/agenten
summary: Alltagstauglicher PKM-Takt aus reibungsarmer Inbox-Erfassung (Fuzzy Finder statt Ordnersuche), automatisiertem Inbox-Processor, Morning Plan (Voice-to-Text), de-aiify und dreiphasigem Evening Daily Review.
tier: core
Rel_AI: 1
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[Executive-Function-Brücke und das Zwei-Wochen-Scheitern von PKM-Systemen]]"
    - "[[Chassis-Engine-Fuel-Modell (Obsidian, Gemini Scribe, API-Key)]]"
  related:
    - "[[Setup-Wizard-Onboarding und PARA-Actionability in Obsidian]]"
    - "[[Obsidian als Agenten-Backend und Frontmatter-Datenbank]]"
created: 2026-12-05 08:55:00
updated: 2026-12-05 08:55:00
status: auto
---

# Capture Now, Organize Later und tägliche Planungs-Review-Routine

Um die [[Executive-Function-Brücke und das Zwei-Wochen-Scheitern von PKM-Systemen|Reibung im Alltag]] auf null zu senken, trennt Paul O'Malley (2026) die schnelle Erfassung strikt von der KI-gestützten Organisation ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#The Workflow: Capture Now, Organize Later|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=1184s" title="00:19:44">(V)</a>):

- **Erfassung & Wiederfinden (*Capture Now, Organize Later*):** Neue Notizen landen ungefiltert in `Inbox/` (etwa ein CSS-Cheat-Sheet während der Arbeit). Statt Ordner zu durchsuchen, springt man per Fuzzy Finder (**`Cmd+O` / `Ctrl+O`**) direkt zur Notiz; anschließend ordnet der **Inbox Processor** den Inhalt automatisch zu, vergibt Titel sowie Tags und verschiebt die Datei in den Zielordner (über *Reveal in Navigation* jederzeit nachvollziehbar) ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#The Workflow: Capture Now, Organize Later|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=1199s" title="00:19:59">(V)</a>, <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=1218s" title="00:20:18">(V)</a>).
- **Morning Plan & `de-aiify`:** Morgens startet der **Morning-Plan-Befehl**, gefüttert durch einen unstrukturierten *Voice-to-Text-Braindump*; die KI formt daraus eine klare Tagesagenda und verlinkt automatisch auf bestehende Projektnotizen. Für menschlich klingende Entwürfe übersetzt der Ad-hoc-Befehl **`de-aiify`** roboterhafte KI-Prosa in den im Setup hinterlegten persönlichen Ton und Dialekt (z. B. Australisches Englisch) ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#My Daily Routine (Morning Plan & Evening Review)|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=1408s" title="00:23:28">(V)</a>, <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=1462s" title="00:24:22">(V)</a>).
- **Dreiphasiger Evening Daily Review („Mental RAM leeren“):** Abends schließt der **Daily Review** den Tag in drei Phasen ab: (1) *Input* (Braindump zu Meetings, offenen Aufgaben, Restgedanken), (2) *Triage* (automatisches Verschlagworten/Ablagen liegengebliebener Inbox-Notizen) und (3) *Migration* (Erstellen einer natürlichsprachlichen Tageszusammenfassung, Abhaken erledigter Punkte und automatisches Übertragen offener Aufgaben in die morgige Daily Note) — sodass man den Rechner abschaltet, ohne offene Schleifen im Kopf mitzunehmen ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#The Workflow: Capture Now, Organize Later|Q1]], [[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#My Daily Routine (Morning Plan & Evening Review)|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=1247s" title="00:20:47">(V)</a>, <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=1489s" title="00:24:49">(V)</a>).
