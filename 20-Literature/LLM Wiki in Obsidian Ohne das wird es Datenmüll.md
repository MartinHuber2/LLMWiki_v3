---
type: literature
tags:
  - informatik/ki
  - informatik/wissensmanagement
  - meta/zettelkasten
source-type: video
source-ref: "https://www.youtube.com/watch?v=7rXwA_1Ye5c"
author: "Marc De Fanti"
year: "2026"
summary: Live-Aufbau eines Obsidian-LLM-Wikis nach Andrej Karpathys Dreischichten-Konzept und Googles Open Knowledge Format (OKF) mit Claude Code inklusive Diskussion von Halluzinations- und Skalierungsgrenzen.
tier: supporting
Rel_AI: 1
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  related:
    - "[[Vom Datenmüll zum LLM-Wiki – Struktur, Standardisierung und Grenzen KI-gepflegter Wissensbasen]]"
    - "[[LLM-Wiki (Karpathy-Architektur)]]"
    - "[[Open Knowledge Format (OKF)]]"
    - "[[KI-Wissensmanagement und LLM-Wikis]]"
created: 2026-12-05 08:42:00
updated: 2026-12-05 08:42:00
status: auto
---

# LLM Wiki in Obsidian: Ohne das wird es Datenmüll

## Zusammenfassung & Kernaussagen

Marc De Fanti (2026) demonstriert, wie sich Obsidian durch Kombination von Andrej Karpathys **LLM-Wiki-Muster** und Googles **Open Knowledge Format (OKF)** mittels Claude Code in eine agenten-gepflegte Wissensdatenbank verwandelt — und erläutert die strukturellen Grenzen des Ansatzes ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Obsidian als Wissensdatenbank für KI-Agenten|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=0s" title="00:00:00">(V)</a>).

### 1. Obsidian als dateibasierte Agenten-Schnittstelle
Weil ein Obsidian-Vault lediglich ein lokaler Ordner verlinkter Klartext-Markdown-Dateien ohne Cloud-, Datenbank- oder Kontozwang ist, benötigen KI-Agenten weder Plugins noch APIs, sondern greifen direkt über das Dateisystem zu ([[Obsidian als dateibasierte Schnittstelle ohne Plugin-Zwang]]) ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Obsidian als Wissensdatenbank für KI-Agenten|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=0s" title="00:00:00">(V)</a>). Lässt man einen Agenten jedoch ohne Regeln schreiben, entsteht statt eines Wissensschatzes unstrukturierter Datenmüll; erforderlich sind klare Regeln zu Lesezugriff, Ablageort, Aktualisierung bestehender Notizen und Neuanlage ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Obsidian als Wissensdatenbank für KI-Agenten|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=28s" title="00:00:28">(V)</a>).

### 2. Karpathys LLM-Wiki vs. RAG
Beim klassischen **Retrieval-Augmented Generation (RAG)** ruft ein System vor jeder Antwort per Vektordatenbank Text-Schnipsel ab und generiert daraus die Antwort; nach der Sitzung ist das aufgebaute Verständnis wieder verloren, sodass bei jeder Anfrage wiederholt Retrieval-Schleifen durchlaufen und Tokens verbrannt werden ([[RAG vs. LLM-Wiki]]) ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Karpathys LLM-Wiki: Warum RAG nicht reicht|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=52s" title="00:00:52">(V)</a>). Das [[LLM-Wiki (Karpathy-Architektur)|LLM-Wiki]] verlagert die Denkarbeit einmalig in den Einleseprozess: Neue Quellen (PDFs, Websites, Transkripte) werden abstrahiert, verknüpft und dauerhaft im Vault gespeichert, sodass das Wissen kumulativ wächst und direkt angesteuert werden kann ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Karpathys LLM-Wiki: Warum RAG nicht reicht|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=135s" title="00:02:15">(V)</a>).

### 3. Drei Schichten und Googles OKF-Standard
Karpathy definiert drei Schichten ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Die drei Schichten und Googles OKF-Standard|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=179s" title="00:02:59">(V)</a>):
- **`raw/`**: Unveränderliche Originaldokumente (nur Lesezugriff für die KI als Referenzwahrheit).
- **`wiki/`**: KI-erstellte und verknüpfte Seiten inklusive `index.md` (Inhaltskatalog) und `log.md` (Änderungsprotokoll).
- **`CLAUDE.md`**: Wichtigste Datei zur Steuerung von Aufbau und Ingest-Verhalten; macht aus einem Chatbot einen disziplinierten Kurator ([[CLAUDE.md als Verhaltensschicht für KI-Agenten]]) ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Die drei Schichten und Googles OKF-Standard|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=215s" title="00:03:35">(V)</a>).

Da Karpathys Gist bewusst abstrakt bleibt und keine Ordnerstruktur vorschreibt, droht beim Teilen oder Skalieren Chaos; Googles [[Open Knowledge Format (OKF)]] liefert dafür ein offenes, agentenunabhängiges Strukturschema (getestet/kompatibel mit Claude Code, Codex, Hermes Agent) ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Die drei Schichten und Googles OKF-Standard|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=236s" title="00:03:56">(V)</a>).

### 4. Live-Setup und Praxis-Ingest
Über das Obsidian-Community-Plugin **Terminal** (im *Integrated*-Modus) wird [[Obsidian-Setup für KI-Agenten (Terminal-Plugin und Claude Code)|Claude Code direkt im Vault-Ordner]] gestartet ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Setup live: Vault, Terminal-Plugin, Claude Code|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=364s" title="00:06:04">(V)</a>). Zunächst wird Karpathys Gist (als ZIP) zum Aufbau von `raw/`, `wiki/` und `CLAUDE.md` eingelesen und danach die GitHub-URL der OKF-Spezifikation übergeben; anschließend überführt Claude Code Rohordner (`Service`, `Transkripte`) in die Wiki-Ordner `Clients` und `Services` samt Graph-View-Verknüpfungen ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Setup live: Vault, Terminal-Plugin, Claude Code|Q1]], [[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Wissen einlesen und die ehrlichen Nachteile|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=391s" title="00:06:31">(V)</a>).

### 5. Ehrliche Nachteile und Multi-Vault-Empfehlung
- **Halluzinationsverfestigung & Informationsverlust:** Kleine Fehler beim Schreiben verfestigen sich als scheinbar geprüfte Grundlage in Folgedurchläufen; zudem lässt die KI mitunter Details weg — deshalb müssen Rohquellen in `raw/` erhalten bleiben ([[Halluzinationsverfestigung in LLM-Wikis]]) ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Wissen einlesen und die ehrlichen Nachteile|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=564s" title="00:09:24">(V)</a>).
- **Skalierungs- & Token-Limit:** Gut geeignet bis ca. 100 Quellen / einige hundert Seiten; darüber kann allein `index.md` ein Kontextfenster füllen und hohen Tokenverbrauch erzeugen ([[Skalierungsgrenzen und Multi-Vault-Strategie bei LLM-Wikis]]) ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Wissen einlesen und die ehrlichen Nachteile|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=582s" title="00:09:42">(V)</a>).
- **Datenschutz:** Alle vom Modell gelesenen `raw/`-Quellen werden über die Server des Anbieters übertragen ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Wissen einlesen und die ehrlichen Nachteile|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=608s" title="00:10:08">(V)</a>).
- **Domänen-Vaults:** Separate Vaults pro Lebensbereich (Business, Privat, Finanzen, Kunden) halten den Index klein, ohne durch zu kleinteilige Aufspaltung (z. B. ein Vault pro Kunde) den Vernetzungseffekt zu zerstören; für Einzelprojekte sehr empfohlen, für ganze Unternehmen begrenzt ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Wissen einlesen und die ehrlichen Nachteile|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=618s" title="00:10:18">(V)</a>).

## Aus dieser Quelle hervorgegangene Notizen

- [[30-Narrative/Vom Datenmüll zum LLM-Wiki – Struktur, Standardisierung und Grenzen KI-gepflegter Wissensbasen|Vom Datenmüll zum LLM-Wiki – Struktur, Standardisierung und Grenzen KI-gepflegter Wissensbasen]]
- [[40-Permanent/LLM-Wiki (Karpathy-Architektur)|LLM-Wiki (Karpathy-Architektur)]]
- [[40-Permanent/RAG vs. LLM-Wiki|RAG vs. LLM-Wiki]]
- [[40-Permanent/Open Knowledge Format (OKF)|Open Knowledge Format (OKF)]]
- [[40-Permanent/CLAUDE.md als Verhaltensschicht für KI-Agenten|CLAUDE.md als Verhaltensschicht für KI-Agenten]]
- [[40-Permanent/Halluzinationsverfestigung in LLM-Wikis|Halluzinationsverfestigung in LLM-Wikis]]
- [[40-Permanent/Skalierungsgrenzen und Multi-Vault-Strategie bei LLM-Wikis|Skalierungsgrenzen und Multi-Vault-Strategie bei LLM-Wikis]]
- [[40-Permanent/Obsidian-Setup für KI-Agenten (Terminal-Plugin und Claude Code)|Obsidian-Setup für KI-Agenten (Terminal-Plugin und Claude Code)]]
- [[40-Permanent/Obsidian als dateibasierte Schnittstelle ohne Plugin-Zwang|Obsidian als dateibasierte Schnittstelle ohne Plugin-Zwang]]
- [[50-MOC/KI-Wissensmanagement und LLM-Wikis|KI-Wissensmanagement und LLM-Wikis]]
