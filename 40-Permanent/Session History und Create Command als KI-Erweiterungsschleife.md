---
type: permanent
tags:
  - informatik/ki/agenten
  - informatik/wissensmanagement
summary: Nutzung gespeicherter Gemini-Scribe-Chatverläufe (Session History) zur Selbstreflexion eigener Denkmuster sowie des Meta-Befehls Create Command zur dialogischen Erstellung eigener Agenten-Workflows.
tier: core
Rel_AI: 4
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[Chassis-Engine-Fuel-Modell (Obsidian, Gemini Scribe, API-Key)]]"
    - "[[Human-in-the-Loop-Korrekturschleife und Gegenlesen bei KI-Wikis]]"
  related:
    - "[[Capture Now, Organize Later und tägliche Planungs-Review-Routine]]"
created: 2026-12-05 08:55:00
updated: 2026-12-05 08:55:00
status: auto
---

# Session History und Create Command als KI-Erweiterungsschleife

Zwei Erweiterungsmechanismen verwandeln das [[Chassis-Engine-Fuel-Modell (Obsidian, Gemini Scribe, API-Key)|Gemini-Scribe-Setup]] von einer starren Vorlage in ein mitwachsendes Werkzeugsystem:

1. **Session History als reflexiver Wissensspeicher:** Das Aktivieren der *Session History* in Gemini Scribe speichert sämtliche KI-Chatverläufe als echte Markdown-Dateien im Vault (unter `Metadata > Gemini Scribe`). Dadurch entsteht mehr als eine bloße „Spielstand-Speicherfunktion“ zum Fortsetzen von Chats: Alle eigenen KI-Interaktionen werden durchsuchbar, verlinkbar und ermöglichen es, das Sprachmodell gezielt frühere Gespräche analysieren zu lassen, um wiederkehrende Muster im eigenen Denken sichtbar zu machen ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#Step 2: Installing the "Engine" (Gemini Scribe)|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=393s" title="00:06:33">(V)</a>).
2. **`Create Command` („Softwareentwickler im Chatfenster“):** Statt auf vordefinierte Workflows beschränkt zu bleiben, führt der Meta-Befehl **`Create Command`** ein kurzes Anforderungsinterview (z. B. zum Bau eines *Content Repurposer*, der technische Notizen für LinkedIn und Threads aufbereitet) und generiert den entsprechenden Prompt-Befehl. Aus Sicherheitsgründen wird das neue Rezept zunächst in `agents updated` abgelegt, sodass der Mensch es per [[Human-in-the-Loop-Korrekturschleife und Gegenlesen bei KI-Wikis|Staging-Freigabe]] bewusst in die aktive Agenten-Datei übernimmt ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#The Workflow: Capture Now, Organize Later|Q1]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=1314s" title="00:21:54">(V)</a>).
