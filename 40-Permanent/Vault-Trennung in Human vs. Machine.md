---
type: permanent
tags:
  - informatik/ki/agenten
  - informatik/wissensmanagement
  - informatik/softwarearchitektur
summary: Strikte Trennung des Vaults in einen schreibgeschützten Human-Bereich (eigene Ideen und Kontext) und einen voll beschreibbaren Machine-Bereich (Agenten-Outputs, Skripte, Logs).
tier: core
Rel_AI: 1
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[CLAUDE.md als Verhaltensschicht für KI-Agenten]]"
  related:
    - "[[Obsidian als Agenten-Backend und Frontmatter-Datenbank]]"
    - "[[LLM-Wiki (Karpathy-Architektur)]]"
created: 2026-12-05 08:48:00
updated: 2026-12-05 08:48:00
status: auto
---

# Vault-Trennung in Human vs. Machine

Eine zentrale Sicherheits- und Qualitätsarchitektur für das Zusammenarbeiten von Mensch und KI in einem Vault ist die harte Trennung zwischen einem **Human-Bereich** und einem **Machine-Bereich** ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#Is Obsidian just text files? Yes, and that's the point|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=78s" title="00:01:18">(V)</a>).

**Kausale Begründung:** KI-Modelle neigen dazu, bestehende Texte eigenmächtig zu konsolidieren und zusammenzufassen, obwohl der Nutzer das gar nicht wünscht. Dabei ist oft nicht mehr erkennbar, ob die Notiz noch die echte Absicht des Autors abbildet oder nur das, was die KI für dessen Absicht hielt ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#Is Obsidian just text files? Yes, and that's the point|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=85s" title="00:01:25">(V)</a>).

**Zugriffsrechte-Modell (durchgesetzt via `AGENTS.md` in jedem Ordner):**
1. **Human-Seite (eigene Ideen & unverfälschter Kontext):** Umfasst Daily Notes, Tasks, Projekte, Personennotizen und eigenen Kontext. Der KI-Agent darf dort Dateien zwar **verschieben oder kopieren**, hat aber striktes **Schreib- und Editierverbot** ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#Should AI edit your notes? Split your vault: human vs machine|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=109s" title="00:01:49">(V)</a>).
2. **Machine-Seite (Roboter-Sandbox):** Hier liegen sämtliche Agenten-Outputs — Skripte, Logs, Recherchen und Workflows. In diesem Ordner besitzt die KI volle Lese-, Schreib- und Bearbeitungsrechte und darf dort frei experimentieren ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#Should AI edit your notes? Split your vault: human vs machine|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=119s" title="00:01:59">(V)</a>).

Im Vergleich zur [[LLM-Wiki (Karpathy-Architektur)|Karpathy-Architektur]] (die `raw/` schützt und `wiki/` durch die KI pflegen lässt) verlagert Michaud den Schreibschutz konsequent auf die persönlichen Gedanken des Nutzers selbst^[inferred].
