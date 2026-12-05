---
type: permanent
tags:
  - informatik/ki/agenten
  - informatik/wissensmanagement
summary: Praktischer Einrichtungsablauf eines LLM-Wikis in Obsidian mithilfe des Community-Plugins Terminal (Integrated-Modus) und Claude Code zum Bootstrapping von Karpathy-Gist und OKF-Schema.
tier: core
Rel_AI: 4
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[Obsidian als dateibasierte Schnittstelle ohne Plugin-Zwang]]"
    - "[[LLM-Wiki (Karpathy-Architektur)]]"
    - "[[Open Knowledge Format (OKF)]]"
    - "[[CLAUDE.md als Verhaltensschicht für KI-Agenten]]"
created: 2026-12-05 08:42:00
updated: 2026-12-05 08:42:00
status: auto
---

# Obsidian-Setup für KI-Agenten (Terminal-Plugin und Claude Code)

Die praktische Einrichtung eines [[LLM-Wiki (Karpathy-Architektur)|LLM-Wikis]] lässt sich direkt innerhalb von Obsidian über das Community-Plugin **Terminal** und den CLI-Agenten **Claude Code** umsetzen ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Setup live: Vault, Terminal-Plugin, Claude Code|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=303s" title="00:05:03">(V)</a>).

**Ablauf des Live-Setups:**
1. **Sauberer Vault:** Einen neuen Vault als lokalen Ordner (im Beispiel `Angebote`) anlegen und standardmäßige Willkommens- oder Testdateien löschen ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Setup live: Vault, Terminal-Plugin, Claude Code|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=318s" title="00:05:18">(V)</a>).
2. **Terminal-Plugin:** Unter *Einstellungen → Externe Erweiterungen* den eingeschränkten Modus verlassen, aus über 6.000 Community-Erweiterungen das Plugin **Terminal** installieren/aktivieren und links über den Modus **Integrated** eine Shell direkt im Vault-Ordner öffnen ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Setup live: Vault, Terminal-Plugin, Claude Code|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=364s" title="00:06:04">(V)</a>).
3. **Karpathy-Gerüst bootstrappen:** Claude Code im Terminal starten, Karpathys Gist als ZIP herunterladen/entpacken und vom Agenten einlesen lassen — Claude Code legt `raw/`, `wiki/` (`index.md`, `log.md`) sowie [[CLAUDE.md als Verhaltensschicht für KI-Agenten|`CLAUDE.md`]] an; die entpackte ZIP-Datei wird danach gelöscht ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Setup live: Vault, Terminal-Plugin, Claude Code|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=391s" title="00:06:31">(V)</a>).
4. **OKF-Schema & Ingest:** Den GitHub-Link zur [[Open Knowledge Format (OKF)|OKF-Spezifikation]] an Claude Code übergeben (Ablage in `raw/` und Ergänzung der `CLAUDE.md`). Anschließend werden Rohordner (`Service`, `Transkripte`) in `raw/` abgelegt und per Anweisung ins Wiki kompiliert (Ergebnisordner `Clients`, `Services` samt Graph-View-Verknüpfung) ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Setup live: Vault, Terminal-Plugin, Claude Code|Q1]], [[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Wissen einlesen und die ehrlichen Nachteile|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=438s" title="00:07:18">(V)</a>).
