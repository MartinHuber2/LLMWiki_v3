---
type: permanent
tags:
  - informatik/ki
  - informatik/wissensmanagement
summary: Systemisches Fehlerverstärkungsrisiko in LLM-Wikis, bei dem kleine Schreibfehler oder Halluzinationen in Folgedurchläufen als geprüfte Wahrheit weiterverwendet werden, sowie Informationsverlust durch selektive KI-Kürzung.
tier: core
Rel_AI: 3
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  related:
    - "[[LLM-Wiki (Karpathy-Architektur)]]"
    - "[[RAG vs. LLM-Wiki]]"
    - "[[Skalierungsgrenzen und Multi-Vault-Strategie bei LLM-Wikis]]"
    - "[[Widerspruchserkennung ohne Überschreiben im KI-Wiki (52-Konflikte-Test)]]"
    - "[[Human-in-the-Loop-Korrekturschleife und Gegenlesen bei KI-Wikis]]"
created: 2026-12-05 08:42:00
updated: 2026-12-05 09:15:00
status: auto
---

# Halluzinationsverfestigung in LLM-Wikis

Ein wesentlicher struktureller Nachteil persistenter [[LLM-Wiki (Karpathy-Architektur)|LLM-Wikis]] besteht darin, dass **Halluzinationen nicht verschwinden, sondern sich im System verfestigen** ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Wissen einlesen und die ehrlichen Nachteile|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=564s" title="00:09:24">(V)</a>).

**Fehlerpropagations-Mechanismus:** Während eine fehlerhafte Antwort im zustandslosen [[RAG vs. LLM-Wiki|RAG-Chat]] nach Sitzungsende verworfen wird^[inferred], wird ein kleiner Schreib- oder Interpretationsfehler beim Kompilieren ins Wiki zu einem **Systemproblem**: Jeder nachfolgende Agentendurchlauf liest die bereits geschriebene Wiki-Seite als vermeintlich geprüfte Grundlage ein und baut darauf weitere Verknüpfungen und Ableitungen auf ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Wissen einlesen und die ehrlichen Nachteile|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=568s" title="00:09:28">(V)</a>). Hinzu kommt das Risiko eines **selektiven Informationsverlusts**: Beim Verdichten lässt die KI mitunter Details weg, die ein Mensch als relevant beibehalten hätte ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Wissen einlesen und die ehrlichen Nachteile|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=600s" title="00:10:00">(V)</a>).

**Architektonische Gegenmaßnahme:** Aus diesem Grund müssen alle Originaldokumente unverändert im **`raw/`-Ordner** liegen bleiben, sodass jede Wiki-Aussage jederzeit gegen die Primärquelle geprüft und korrigiert werden kann ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Wissen einlesen und die ehrlichen Nachteile|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=576s" title="00:09:36">(V)</a>).

Patrick Tlauka (2026) ergänzt dies um eine **[[Widerspruchserkennung ohne Überschreiben im KI-Wiki (52-Konflikte-Test)|nicht-überschreibende Konfliktauflösung]]**: Widerspricht eine neue Information bestehenden Wiki-Inhalten (im Praxistest 3/3 gezielt eingestreute Falschaussagen sowie 52 Alt-Konflikte im realen Bestand), darf der KI-Agent keine Seite stillschweigend überschreiben und niemals eigenmächtig entscheiden, wer recht hat ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Praxistest: Wiki-Ingest live mit versteckten Fehlern|Q2]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1718s" title="00:28:38">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1777s" title="00:29:37">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1812s" title="00:30:12">(V)</a>). Stattdessen setzt er einen sichtbaren Warnkasten mit beiden Quellen, protokolliert jeden Ingest-Lauf und wartet die Bereinigung in der **Primärquelle** durch den Menschen ab, bevor das Wiki aktualisiert wird — ergänzt um [[Human-in-the-Loop-Korrekturschleife und Gegenlesen bei KI-Wikis]] (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1888s" title="00:31:28">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1919s" title="00:31:59">(V)</a>).
