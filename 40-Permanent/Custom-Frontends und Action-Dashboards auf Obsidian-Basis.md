---
type: permanent
tags:
  - informatik/softwarearchitektur
  - informatik/ki/agenten
summary: Aufbau maßgeschneiderter UI-Frontends auf Basis lokaler Obsidian-Markdown-Dateien, die mittels historischer Properties höchste Hebelaufgaben („Needs You“) priorisieren und direkte Aktionen auslösen.
tier: core
Rel_AI: 4
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[Obsidian als Agenten-Backend und Frontmatter-Datenbank]]"
    - "[[Deterministische API-Kollektoren statt probabilistischer KI-Datenerfassung]]"
  related:
    - "[[Die drei Säulen eines Obsidian-Backends]]"
    - "[[Obsidian-Setup für KI-Agenten (Terminal-Plugin und Claude Code)]]"
created: 2026-12-05 08:48:00
updated: 2026-12-05 09:04:00
status: auto
---

# Custom-Frontends und Action-Dashboards auf Obsidian-Basis

Sobald ein Vault als strukturiertes [[Obsidian als Agenten-Backend und Frontmatter-Datenbank|Markdown- und Frontmatter-Backend]] aufgebaut ist, bleibt die Darstellungsschicht vollständig austauschbar: Statt dauerhaft im Terminal (z. B. mit Claude Code oder Pi-Harness) oder in der reinen Obsidian-Oberfläche zu arbeiten, lässt sich ein **eigenes Frontend-Betriebssystem** auf dieselben lokalen Dateien aufsetzen ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#Can you build a custom app on top of Obsidian?|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=344s" title="00:05:44">(V)</a>).

**Funktionsweise in Michauds Implementierung (UX inspiriert von Apple Music, PS5 und Steam OS):**
1. **Identische Datenbasis:** Das Custom-Frontend liest exakt dieselben Markdown-Dateien und startet dieselben Skripte und Integrationen wie das Terminal, ordnet sie jedoch ergonomischer nach Tagesverlauf an ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#How an AI dashboard picks your highest-leverage tasks|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=374s" title="00:06:14">(V)</a>).
2. **Hebel-Priorisierung (`Needs You`-Dropdown):** Da alle historischen Frontmatter-Metriken und Agenten-Logs vorliegen, schlägt das System fundiert genau die Aufgaben mit dem höchsten geschäftlichen Hebel (*highest-leverage tasks*) vor ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#How an AI dashboard picks your highest-leverage tasks|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=390s" title="00:06:30">(V)</a>).
3. **Direkte Aktionsauslösung statt reiner Anzeige:** Über angebundene Backends (z. B. Gmail-Integration oder Google Workspace / GitHub CLI) lassen sich direkt aus dem Dashboard E-Mails entwerfen und versenden, Video-Shorts erzeugen oder Content-Recherchen anstoßen — etwa indem Agenten 5 bis 10 YouTube-Videos inklusive Kommentaren auswerten und Themenvorschläge direkt mit den historischen Kanaldaten abgleichen ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#How an AI dashboard picks your highest-leverage tasks|Q1]], [[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#How to research YouTube comments with AI agents|Q1]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=406s" title="00:06:46">(V)</a>, <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=419s" title="00:06:59">(V)</a>).

Ben AI (Tip #11 & #17) differenziert **drei Dashboard-Klassen** auf Basis eines Second Brains und warnt ausdrücklich vor dekorativen Graphen ohne Entscheidungsnutzen ([[10-Raw/18 Tips to Set Up Your Ultimate AI Second Brain for 2027 (Quelle).md#Tip #11|Q2]], <a href="https://www.youtube.com/watch?v=pXHpUyC54uQ&t=1030s" title="00:17:10">(V)</a>):
- **Allgemeine Tagesübersicht** (Prioritäten, Wochenentscheidungen, Team-Status, Meeting-Vorbereitung),
- **Abteilungs-Dashboards** (z. B. Sales-Dashboard mit vorbereiteten Tagesanrufen und Deal-Status, das den Blick ins CRM ersetzt; Marketing-Insights; Operations-Deadlines),
- **Ad-hoc-Problem-Dashboards** (z. B. Ursachenanalyse verlängerter Onboarding-Zeiten aus Meeting-Notizen). Im Teamkontext lassen sich solche Dashboards durch einen festen Owner erstellen und als Claude-Artifact oder über Vercel bereitstellen ([[10-Raw/18 Tips to Set Up Your Ultimate AI Second Brain for 2027 (Quelle).md#Tip #17|Q2]], <a href="https://www.youtube.com/watch?v=pXHpUyC54uQ&t=1575s" title="00:26:15">(V)</a>).
