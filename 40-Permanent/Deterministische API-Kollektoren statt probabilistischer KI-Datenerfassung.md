---
type: permanent
tags:
  - informatik/softwarearchitektur
  - informatik/ki/agenten
summary: Automatisierte API-Kollektor-Skripte befüllen Frontmatter-Properties der Daily Notes deterministisch ohne probabilistische KI-Filterung, sodass historische Daten konsistent bleiben.
tier: core
Rel_AI: 3
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[Obsidian als Agenten-Backend und Frontmatter-Datenbank]]"
  related:
    - "[[Single Source of Truth für Zahlen und Regeln im Wiki]]"
    - "[[Custom-Frontends und Action-Dashboards auf Obsidian-Basis]]"
created: 2026-12-05 08:48:00
updated: 2026-12-05 08:48:00
status: auto
---

# Deterministische API-Kollektoren statt probabilistischer KI-Datenerfassung

Ein häufiger Architekturfehler bei KI-gestützten Produktivitätssystemen besteht darin, quantitative Messwerte durch Sprachmodelle selbst zusammentragen zu lassen. Im [[Obsidian als Agenten-Backend und Frontmatter-Datenbank|Obsidian-Backend]] von Eric Michaud werden Datenerfassung und KI-Auswertung deshalb sauber getrennt ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#How to auto-fill Obsidian properties with API data|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=177s" title="00:02:57">(V)</a>):

- **Zeitgesteuerte Kollektor-Skripte:** Jede angebundene Plattform (YouTube über die offizielle API, Skool, Instagram, TikTok) besitzt ein eigenes kleines Kollektor-Skript, das planmäßig läuft und exakte Kennzahlen direkt in die YAML-Frontmatter-Properties der jeweiligen Daily Note schreibt ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#How to auto-fill Obsidian properties with API data|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=177s" title="00:02:57">(V)</a>).
- **Vorteil gegenüber KI-Erfassung:** Weil die Erhebung rein programmatisch über API-Aufrufe stattfindet, laufen die Kennzahlen **nicht durch die probabilistischen Filter eines Sprachmodells** — exakt dieselben Daten werden jeden Tag auf exakt dieselbe reproduzierbare Weise erfasst ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#How to auto-fill Obsidian properties with API data|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=195s" title="00:03:15">(V)</a>). Beim Öffnen der Daily Note liegt sofort ein verlässlicher Schnappschuss aller Kennzahlen vor, auf dessen Basis nachgelagerte KI-Agenten (ohne vorangehende Datenbeschaffung) direkt verlässliche Empfehlungen berechnen können ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#How to auto-fill Obsidian properties with API data|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=204s" title="00:03:24">(V)</a>).
