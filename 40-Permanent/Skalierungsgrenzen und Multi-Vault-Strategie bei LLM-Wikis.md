---
type: permanent
tags:
  - informatik/ki
  - informatik/wissensmanagement
  - informatik/softwarearchitektur
summary: Kontextfenster- und Token-Grenzen ab wenigen hundert Wiki-Seiten, Cloud-Datenschutzrisiken sowie domänengetrennte Multi-Vault-Strategie als Balance zwischen Fokus und Vernetzung.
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
    - "[[Halluzinationsverfestigung in LLM-Wikis]]"
    - "[[RAG vs. LLM-Wiki]]"
created: 2026-12-05 08:42:00
updated: 2026-12-05 09:04:00
status: auto
---

# Skalierungsgrenzen und Multi-Vault-Strategie bei LLM-Wikis

Der dateibasierte [[LLM-Wiki (Karpathy-Architektur)|LLM-Wiki-Ansatz]] funktioniert laut Andrej Karpathy besonders zuverlässig bei rund **100 Quellen bzw. einigen hundert Seiten** ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Wissen einlesen und die ehrlichen Nachteile|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=582s" title="00:09:42">(V)</a>). Darüber hinaus zeigen sich drei strukturelle Grenzen:

1. **Kontextfenster- und Token-Explosion:** Mit wachsendem Bestand nimmt die Komplexität zu; bereits die zentrale `index.md` kann allein ein ganzes Kontextfenster füllen. Übersteigt die Wissensbasis das Kontextfenster, steigt der Token-Verbrauch beim Durchlesen stark an ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Wissen einlesen und die ehrlichen Nachteile|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=588s" title="00:09:48">(V)</a>).
2. **Server-Übertragung / Datenschutz:** Obwohl der Vault lokal liegt, wird jedes vom Cloud-Sprachmodell gelesene Dokument — inklusive jeder Quelle in `raw/` — über die Server des KI-Anbieters übertragen ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Wissen einlesen und die ehrlichen Nachteile|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=608s" title="00:10:08">(V)</a>).
3. **Unternehmens-Skalierung:** Für persönliche Einzelprojekte eignet sich das Muster sehr gut; beim Ausrollen über ganze Unternehmen stößt es an seine praktischen Grenzen ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Wissen einlesen und die ehrlichen Nachteile|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=688s" title="00:11:28">(V)</a>).

**Gegenmaßnahme (Multi-Vault-Strategie):** Marc De Fanti empfiehlt **getrennte Vaults pro Lebensbereich oder Projekt-Domäne** (z. B. Business, Privat, Finanzen, Kunden), damit etwa Hobby-Notizen und Kundenprojekte nicht denselben Index aufblähen ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Wissen einlesen und die ehrlichen Nachteile|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=618s" title="00:10:18">(V)</a>). Eine zu feine Zersplitterung (etwa ein eigener Vault pro einzelnem Kunden) ist hingegen kontraproduktiv, weil dadurch bereichsübergreifende Querverbindungen verloren gehen ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Wissen einlesen und die ehrlichen Nachteile|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=645s" title="00:10:45">(V)</a>).

**Kontext-Überladung innerhalb eines Vaults (*Lost in the Middle*):** Eric Michaud beschreibt das komplementäre Skalierungsproblem auf Chat-Ebene: Wer den gesamten Vault-Kontext in jeden Prompt lädt (in der irrigen Annahme, „mehr Kontext = bessere Antwort“), „ertränkt“ den Agenten — analog zu einem Menschen, dem man einen Stapel Referenzordner vorlegt, sodass nur Anfang und Ende wahrgenommen werden, während der Mittelteil verloren geht ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#Why too much context makes AI agents worse|Q2]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=257s" title="00:04:17">(V)</a>). Abhilfe schaffen eine kompakte **Vault-Map (TL;DR)** und ordnerspezifische **`AGENTS.md`**-Dateien, über die der Agent selektiv nur den aufgabenrelevanten Unterordner liest ([[Selbstverbessernde Agenten-Workflows durch Vault-Map und Findings-Dateien]]) ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#How AI agents get better every run (vault map + findings)|Q2]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=285s" title="00:04:45">(V)</a>).

**Gegenposition „Single Second Brain + eingefrorene Ordnerstruktur“ (Ben AI, Tip #5 & #6):** Im Kontrast zu De Fantis Multi-Vault-Empfehlung rät Ben AI dazu, **einen einzigen Second-Brain-Ordner** zu führen (selbst für mehrere Unternehmen über Unterordner) und nur bei völlig kontextfreien Geschäften oder strikter Privat-/Berufstrennung zu spalten — weil mehrere Ordner zu Verwaltungschaos und ständiger Chat-Auswahl führen, während eine gute `AGENTS.md`-Routing-Tabelle das Kontext-Routing übernimmt ([[10-Raw/18 Tips to Set Up Your Ultimate AI Second Brain for 2027 (Quelle).md#Tip #5|Q3]], <a href="https://www.youtube.com/watch?v=pXHpUyC54uQ&t=554s" title="00:09:14">(V)</a>). Zusätzlich empfiehlt Tip #6, die Ordnerstruktur einmal festzulegen und danach **nicht mehr laufend umzubauen**, weil jede Umbenennung (z. B. Kunden in „aktiv/vergangen“ splitten) bestehende Agenten-Pfade bricht, solange `AGENTS.md` nicht nachgezogen wurde ([[10-Raw/18 Tips to Set Up Your Ultimate AI Second Brain for 2027 (Quelle).md#Tip #6|Q3]], <a href="https://www.youtube.com/watch?v=pXHpUyC54uQ&t=582s" title="00:09:42">(V)</a>).
