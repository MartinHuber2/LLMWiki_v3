---
type: narrative
tags:
  - informatik/ki
  - informatik/wissensmanagement
  - meta/zettelkasten
sources:
  - "[[20-Literature/LLM Wiki in Obsidian Ohne das wird es Datenmüll]]"
summary: Argumentationskette von Obsidians Dateisystem-Hebel über Karpathys dreischichtiges LLM-Wiki und Googles OKF bis zu Halluzinations- und Skalierungsgrenzen.
Rel_AI: 2
Rel_User:
links:
  uses:
    - "[[20-Literature/LLM Wiki in Obsidian Ohne das wird es Datenmüll]]"
  related:
    - "[[LLM-Wiki (Karpathy-Architektur)]]"
    - "[[RAG vs. LLM-Wiki]]"
    - "[[Open Knowledge Format (OKF)]]"
    - "[[Halluzinationsverfestigung in LLM-Wikis]]"
    - "[[Skalierungsgrenzen und Multi-Vault-Strategie bei LLM-Wikis]]"
created: 2026-12-05 08:42:00
updated: 2026-12-05 08:42:00
status: auto
---

# Vom Datenmüll zum LLM-Wiki – Struktur, Standardisierung und Grenzen KI-gepflegter Wissensbasen

Der Ausgangspunkt für KI-gepflegte Wissensbasen liegt in einer technischen Eigenschaft von Obsidian: Weil ein Vault aus lokalen Klartext-Markdown-Dateien besteht, benötigt ein KI-Agent weder Plugins noch APIs oder eine Vektordatenbank, um direkt Dateien zu lesen und zu schreiben ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Obsidian als Wissensdatenbank für KI-Agenten|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=0s" title="00:00:00">(V)</a>). Dieser [[Obsidian als dateibasierte Schnittstelle ohne Plugin-Zwang|direkte Dateizugriff]] erzeugt ohne verbindliche Regeln jedoch lediglich unstrukturierten Datenmüll ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Obsidian als Wissensdatenbank für KI-Agenten|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=28s" title="00:00:28">(V)</a>).

Um diese Lücke zu schließen, stellt Andrej Karpathy seinem [[LLM-Wiki (Karpathy-Architektur)|LLM-Wiki-Konzept]] die Kritik an klassischen Retrieval-Pipelines voran: Beim [[RAG vs. LLM-Wiki|zustandslosen RAG]] sucht die KI bei jeder Frage erneut per Vektordatenbank nach Schnipseln, verwirft das Verständnis nach der Antwort und verbrennt wiederholt Tokens ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Karpathys LLM-Wiki: Warum RAG nicht reicht|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=52s" title="00:00:52">(V)</a>). Das LLM-Wiki verlagert die kognitive Arbeit stattdessen einmalig in den Ingest-Prozess und trennt strikt zwischen unveränderlichem Roharchiv (`raw/`), dem gepflegten Wiki (`wiki/` mit `index.md` und `log.md`) sowie der steuernden Regeldatei [[CLAUDE.md als Verhaltensschicht für KI-Agenten|`CLAUDE.md`]] ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Die drei Schichten und Googles OKF-Standard|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=179s" title="00:02:59">(V)</a>).

Weil Karpathys Entwurf bewusst abstrakt bleibt und keine konkreten Ordner- oder Formatregeln vorgibt, droht bei individueller Umsetzung dennoch Inkompatibilität ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Die drei Schichten und Googles OKF-Standard|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=236s" title="00:03:56">(V)</a>). Das [[Open Knowledge Format (OKF)|Open Knowledge Format (OKF)]] von Google ergänzt daher die fehlende Strukturvorgabe: Karpathy liefert die Prozesslogik (*Was* beim Ingest passiert), OKF das Dateiformat (*Wie* abgelegt wird) und `CLAUDE.md` das für jeden Agenten lesbare Regelwerk ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Wissen einlesen und die ehrlichen Nachteile|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=659s" title="00:10:59">(V)</a>). Praktisch lässt sich das Setup über das [[Obsidian-Setup für KI-Agenten (Terminal-Plugin und Claude Code)|Terminal-Plugin und Claude Code]] in wenigen Minuten aufsetzen ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Setup live: Vault, Terminal-Plugin, Claude Code|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=303s" title="00:05:03">(V)</a>).

Gleichzeitig zeigt die Praxis klare Grenzen: Erstens können sich Fehler im Wiki durch [[Halluzinationsverfestigung in LLM-Wikis|Selbstreferenzierung verstärken]], weshalb das Roharchiv `raw/` unveränderlich bleiben muss; zweitens drohen [[Skalierungsgrenzen und Multi-Vault-Strategie bei LLM-Wikis|Kontextfenster-Überlauf]] ab einigen hundert Seiten sowie vollständige Datenübertragung an Cloud-Anbieter, was getrennte Vaults nach Lebensbereichen nahelegt ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Wissen einlesen und die ehrlichen Nachteile|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=564s" title="00:09:24">(V)</a>).
