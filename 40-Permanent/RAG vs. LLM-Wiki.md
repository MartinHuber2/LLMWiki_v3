---
type: permanent
tags:
  - informatik/ki
  - informatik/wissensmanagement
  - meta/zettelkasten
summary: Gegenüberstellung von Retrieval-Augmented Generation (zustandslose Ad-hoc-Suche mit wiederholtem Token-Verbrauch) und dem LLM-Wiki (persistente Kompilierung beim Einlesen).
tier: core
Rel_AI: 1
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  related:
    - "[[LLM-Wiki (Karpathy-Architektur)]]"
    - "[[Skalierungsgrenzen und Multi-Vault-Strategie bei LLM-Wikis]]"
    - "[[Halluzinationsverfestigung in LLM-Wikis]]"
created: 2026-12-05 08:42:00
updated: 2026-12-05 08:42:00
status: auto
---

# RAG vs. LLM-Wiki

Die Gegenüberstellung **RAG vs. LLM-Wiki** beschreibt den paradigmatischen Unterschied zwischen zustandsloser Informationssuche zur Abfragezeit und kumulativer Wissenskompilierung zur Einlesezeit ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Karpathys LLM-Wiki: Warum RAG nicht reicht|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=52s" title="00:00:52">(V)</a>).

Bei **Retrieval-Augmented Generation (RAG)** durchsucht ein System vor jeder Antwort eine Vektordatenbank nach semantisch ähnlichen Textausschnitten („Schnipseln“) und verwendet diese als temporäre Grundlage zur Antwortgenerierung ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Karpathys LLM-Wiki: Warum RAG nicht reicht|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=58s" title="00:00:58">(V)</a>). Wie Andrej Karpathy kritisiert, ist dieses Verfahren **zustandslos und ineffizient**: Sobald die Antwort generiert wurde, geht das gebildete Verständnis wieder verloren ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Karpathys LLM-Wiki: Warum RAG nicht reicht|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=83s" title="00:01:23">(V)</a>). Bei jeder erneuten Frage fängt die KI wieder bei Null an, durchläuft dieselbe Vektorsuche für bereits früher abgerufene Informationen und verbrennt wiederholt Tokens, ohne dass sich Wissen ansammelt ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Karpathys LLM-Wiki: Warum RAG nicht reicht|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=104s" title="00:01:44">(V)</a>).

Im **[[LLM-Wiki (Karpathy-Architektur)|LLM-Wiki]]** wird diese Arbeit umgedreht: Neue Quellen (z. B. PDFs oder Websites) werden einmalig beim Einlesen abstrahiert, mit bestehenden Notizen verknüpft und als Markdown-Dateien im Vault persistiert ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Karpathys LLM-Wiki: Warum RAG nicht reicht|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=135s" title="00:02:15">(V)</a>). Folgeabfragen steuern das bereits verdichtete Wissen direkt über die Indexdatei an, anstatt die gesamte Retrieval-Schleife zu wiederholen ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Karpathys LLM-Wiki: Warum RAG nicht reicht|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=160s" title="00:02:40">(V)</a>). Formal entspricht das dem Übergang von On-Demand-Neuberechnung zu materialisierter Vorberechnung (*Pre-Computation* / Kompilierung)^[inferred], bringt jedoch spezifische Folgeprobleme wie [[Halluzinationsverfestigung in LLM-Wikis]] und [[Skalierungsgrenzen und Multi-Vault-Strategie bei LLM-Wikis|Kontextfenster-Limits]] mit sich ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Wissen einlesen und die ehrlichen Nachteile|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=564s" title="00:09:24">(V)</a>).
