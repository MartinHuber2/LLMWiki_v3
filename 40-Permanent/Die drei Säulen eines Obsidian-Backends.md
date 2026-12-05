---
type: permanent
tags:
  - informatik/softwarearchitektur
  - informatik/wissensmanagement
summary: Michauds Drei-Säulen-Synthese für ein funktionierendes Obsidian-Backend: (1) Markdown mit Frontmatter-Properties, (2) AGENTS.md pro Ordner und (3) Findings-Tracking.
tier: core
Rel_AI: 5
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[Obsidian als Agenten-Backend und Frontmatter-Datenbank]]"
    - "[[CLAUDE.md als Verhaltensschicht für KI-Agenten]]"
    - "[[Selbstverbessernde Agenten-Workflows durch Vault-Map und Findings-Dateien]]"
created: 2026-12-05 08:48:00
updated: 2026-12-05 08:48:00
status: auto
---

# Die drei Säulen eines Obsidian-Backends

Auch wenn ein voll ausgebautes [[Custom-Frontends und Action-Dashboards auf Obsidian-Basis|KI-Frontend-System]] komplex wirkt, beruht es laut Eric Michaud (2026) im Kern auf der Kombination von lediglich **drei einfachen Bausteinen** ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#The 3 things that make an Obsidian backend work|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=455s" title="00:07:35">(V)</a>):

1. **Markdown-Dateien mit strukturierten Frontmatter-Properties:** Liefern die datenbankartige, maschinenlesbare Struktur über alle Daily Notes und Objekte hinweg ([[Obsidian als Agenten-Backend und Frontmatter-Datenbank]]) ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#The 3 things that make an Obsidian backend work|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=458s" title="00:07:38">(V)</a>).
2. **Eine `AGENTS.md` an der Spitze jedes Ordners:** Begrenzt Zugriffsrechte ([[Vault-Trennung in Human vs. Machine]]) und verhindert Kontext-Überladung beim Navigieren durch den Vault ([[CLAUDE.md als Verhaltensschicht für KI-Agenten]]) ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#The 3 things that make an Obsidian backend work|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=462s" title="00:07:42">(V)</a>).
3. **Konsequentes Tracking von `Findings`:** Speichert Resultate und Lektionen aus jedem Lauf, damit sich Agenten über die Zeit iterativ selbst verbessern ([[Selbstverbessernde Agenten-Workflows durch Vault-Map und Findings-Dateien]]) ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#The 3 things that make an Obsidian backend work|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=467s" title="00:07:47">(V)</a>).
