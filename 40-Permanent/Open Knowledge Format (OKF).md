---
type: permanent
tags:
  - informatik/ki
  - informatik/wissensmanagement
  - informatik/softwarearchitektur
summary: Offener Standard von Google (GitHub: GoogleCloudPlatform/knowledge-catalog), der Karpathys abstraktes LLM-Wiki-Muster in ein einheitliches, agentenunabhängiges und teamfähiges Dateiformat überführt.
tier: core
Rel_AI: 2
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  extends:
    - "[[LLM-Wiki (Karpathy-Architektur)]]"
  uses:
    - "[[CLAUDE.md als Verhaltensschicht für KI-Agenten]]"
  related:
    - "[[Obsidian-Setup für KI-Agenten (Terminal-Plugin und Claude Code)]]"
created: 2026-12-05 08:42:00
updated: 2026-12-05 08:42:00
status: auto
---

# Open Knowledge Format (OKF)

Das **Open Knowledge Format (OKF)** ist ein von Google (2026, veröffentlicht im GitHub-Repository `GoogleCloudPlatform/knowledge-catalog/okf/SPEC.md`) entwickelter offener Standard, der Andrej Karpathys [[LLM-Wiki (Karpathy-Architektur)|LLM-Wiki-Konzept]] in eine verbindliche Dateistruktur übersetzt ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Die drei Schichten und Googles OKF-Standard|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=261s" title="00:04:21">(V)</a>).

**Problemstellung:** Da Karpathys Gist bewusst abstrakt bleibt und keine Ordner- oder Formatvorgaben macht, implementiert jeder Anwender eigene Strukturen — das erschwert Austausch, Skalierung und Zusammenarbeit im Team erheblich ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Die drei Schichten und Googles OKF-Standard|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=236s" title="00:03:56">(V)</a>).

**Arbeitsteilung:** Während Karpathys LLM-Wiki die **Prozesslogik** vorgibt (*was* beim Eintreffen einer neuen Quelle zu tun ist), definiert das OKF das **Format-Schema** (*wie* Dokumente und Ordner aufgebaut sein müssen) ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Wissen einlesen und die ehrlichen Nachteile|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=500s" title="00:08:20">(V)</a>). Im Zusammenspiel mit der [[CLAUDE.md als Verhaltensschicht für KI-Agenten|`CLAUDE.md`]] wird die Wissensbasis austauschbar: Unterschiedliche Personen und unterschiedliche Agenten (Claude Code, Codex, Hermes Agent) arbeiten nach demselben Standard auf demselben Vault ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Die drei Schichten und Googles OKF-Standard|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=265s" title="00:04:25">(V)</a>).
