---
type: permanent
tags:
  - informatik/ki/agenten
  - informatik/softwarearchitektur
summary: Einbindung von Claude Code direkt in Obsidian über BRAT + Claudian-Plugin sowie Installation von Kepanos Obsidian Skills (CLI, Canvases, Links, Properties) und Excalidraw-Skill.
tier: core
Rel_AI: 3
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[Obsidian-Setup für KI-Agenten (Terminal-Plugin und Claude Code)]]"
    - "[[Obsidian als dateibasierte Schnittstelle ohne Plugin-Zwang]]"
  related:
    - "[[Acht-Ordner-Lebenszyklus-Struktur für Obsidian mit Claude Code]]"
created: 2026-12-05 09:09:00
updated: 2026-12-05 09:09:00
status: auto
---

# Claudian-Plugin, BRAT und Obsidian Skills (Kepano) für Claude Code

Statt zwischen Obsidian und VS Code bzw. einem externen Terminal hin- und herzuwechseln, integriert Julian Ivanov (2026) **Claude Code direkt als Chatfenster in die Obsidian-Oberfläche**, damit Markdown-Formatierung, Graph View und Agenten-Chat nahtlos ineinandergreifen ([[10-Raw/Obsidian + Claude Code So baust du dein zweites Gehirn (Quelle).md#Das Setup|Q1]], <a href="https://www.youtube.com/watch?v=NVUCQ-pzBn4&t=681s" title="00:11:21">(V)</a>):

- **BRAT + Claudian-Plugin:** Nach Aktivieren der Community-Erweiterungen wird das Beta-Installer-Plugin **BRAT** (im Transkript „Bread“) installiert. Darüber lässt sich über die GitHub-URL `github.com/YishenTu/claudian` das **Claudian**-Plugin („Open Claudian“) hinzufügen und mit dem eigenen Claude-Account verknüpfen (erfordert mindestens den **Pro-Plan** ab ca. 18 €/Monat mit Tages-/Wochenlimits oder den **Max-Plan** ca. 90 €/Monat für Dauernutzung) ([[10-Raw/Obsidian + Claude Code So baust du dein zweites Gehirn (Quelle).md#Das Setup|Q1]], <a href="https://www.youtube.com/watch?v=NVUCQ-pzBn4&t=720s" title="00:12:00">(V)</a>, <a href="https://www.youtube.com/watch?v=NVUCQ-pzBn4&t=807s" title="00:13:27">(V)</a>).
- **Kepanos `obsidian-skills` & Excalidraw:** Um Claude Code die exakte Syntax von Obsidian beizubringen, installiert man über das Webfetch-Tool (z. B. mit Modell **Sonnet** im *YOLO-Mode*) die fünf offiziellen Skills aus `github.com/kepano/obsidian-skills`, die dem Agenten die Nutzung der **Obsidian CLI**, das Erstellen von **Canvases** sowie korrekte Wikilinks und Frontmatter-Eigenschaften erklären. Ergänzt um Plugins/Skills wie **Excalidraw**, **Tasks** und **Calendar** generiert Claude sogar komplexe Diagramme direkt als `.excalidraw`-Dateien im Vault ([[10-Raw/Obsidian + Claude Code So baust du dein zweites Gehirn (Quelle).md#5 Vorteile eines zweiten Gehirns|Q1]], [[10-Raw/Obsidian + Claude Code So baust du dein zweites Gehirn (Quelle).md#Das Setup|Q1]], <a href="https://www.youtube.com/watch?v=NVUCQ-pzBn4&t=528s" title="00:08:48">(V)</a>, <a href="https://www.youtube.com/watch?v=NVUCQ-pzBn4&t=851s" title="00:14:11">(V)</a>).
