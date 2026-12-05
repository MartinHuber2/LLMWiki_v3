---
type: literature
tags:
  - informatik/ki/agenten
  - informatik/wissensmanagement
  - informatik/softwarearchitektur
source-type: video
source-ref: "https://www.youtube.com/watch?v=NVUCQ-pzBn4"
author: "Julian Ivanov | KI-Automatisierung"
year: "2026"
summary: Vollständige deutschsprachige Anleitung zum Aufbau eines Obsidian-Second-Brains mit Claude Code/Cowork (Claudian, Kepano-Skills, 8-Ordner-System, Onboarding-CLAUDE.md, Workflows, Compound-Effekt und AnuPuccin-Design).
tier: supporting
Rel_AI: 1
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  related:
    - "[[Vom leeren Chat zum kumulativen Kontext-Asset – Aufbau und Compound-Effekt mit Obsidian und Claude Code]]"
    - "[[Der Compound-Effekt im KI-Wissensmanagement]]"
    - "[[Acht-Ordner-Lebenszyklus-Struktur für Obsidian mit Claude Code]]"
    - "[[KI-Wissensmanagement und LLM-Wikis]]"
created: 2026-12-05 09:09:00
updated: 2026-12-05 09:09:00
status: auto
---

# Obsidian + Claude Code: So baust du dein zweites Gehirn

## Zusammenfassung & Kernaussagen

Julian Ivanov (2026) demonstriert ein modular aufgebautes Wissens-Betriebssystem aus **Obsidian**, **Claude Code / Cowork** und einer selbstkonfigurierenden `CLAUDE.md`, das das klassische Problem wiederkehrender Session-Neustarts löst ([[10-Raw/Obsidian + Claude Code So baust du dein zweites Gehirn (Quelle).md#Einleitung|Q1]], <a href="https://www.youtube.com/watch?v=NVUCQ-pzBn4&t=0s" title="00:00:00">(V)</a>).

### 1. Die 5 Vorteile eines Second Brains
1. **Kein Wissensverlust mehr:** Lösungen aus Chats landen dauerhaft als Markdown-Dateien im Vault statt in Chatverläufen verloren zu gehen ([[10-Raw/Obsidian + Claude Code So baust du dein zweites Gehirn (Quelle).md#5 Vorteile eines zweiten Gehirns|Q1]], <a href="https://www.youtube.com/watch?v=NVUCQ-pzBn4&t=192s" title="00:03:12">(V)</a>).
2. **Tiefer Kontext statt generischer Antworten:** `Kontext/`-Dateien (Schreibstil, ICP, Branding, Angebot) sowie Daily Notes und Meeting-Notizen steuern jede Aufgabe ([[10-Raw/Obsidian + Claude Code So baust du dein zweites Gehirn (Quelle).md#5 Vorteile eines zweiten Gehirns|Q1]], <a href="https://www.youtube.com/watch?v=NVUCQ-pzBn4&t=239s" title="00:03:59">(V)</a>).
3. **Selbstwachsender Kontext durch Korrektur:** Stilfeedback (z. B. Verbot von Gedankenstrichen unter *No-Gos*) speichert Claude eigenständig in die Schreibstil-Datei ([[Human-in-the-Loop-Korrekturschleife und Gegenlesen bei KI-Wikis]]) ([[10-Raw/Obsidian + Claude Code So baust du dein zweites Gehirn (Quelle).md#5 Vorteile eines zweiten Gehirns|Q1]], <a href="https://www.youtube.com/watch?v=NVUCQ-pzBn4&t=311s" title="00:05:11">(V)</a>).
4. **Datenhoheit & Tool-Unabhängigkeit:** Obsidian ist nur ein Wrapper um lokale Textdateien; Claude Cowork, Claude Code, Codex und künftige KIs greifen ohne Export auf denselben Ordner zu ([[Anbieterunabhängigkeit durch lokales Second Brain]]) ([[10-Raw/Obsidian + Claude Code So baust du dein zweites Gehirn (Quelle).md#5 Vorteile eines zweiten Gehirns|Q1]], <a href="https://www.youtube.com/watch?v=NVUCQ-pzBn4&t=368s" title="00:06:08">(V)</a>).
5. **Skill-Referenzierung ohne Duplikate:** Skills (`SKILL.md` für LinkedIn/E-Mails) verweisen zentral auf den `Kontext/`-Ordner statt eigene Kopien zu pflegen; ergänzt durch lokale Plugins wie **Excalidraw** (per Skill direkt durch Claude erstellt) ([[Referenz-Trennung zwischen Skills und Second-Brain-Kontext]]) ([[10-Raw/Obsidian + Claude Code So baust du dein zweites Gehirn (Quelle).md#5 Vorteile eines zweiten Gehirns|Q1]], <a href="https://www.youtube.com/watch?v=NVUCQ-pzBn4&t=424s" title="00:07:04">(V)</a>).

### 2. Setup, 8-Ordner-System & Onboarding-`CLAUDE.md`
- **Technisches Setup:** Neben Cowork oder VS Code erfolgt die direkte Integration über **BRAT** (im Transkript „Bread“) → **Claudian** (`github.com/YishenTu/claudian`, mit Pro-Plan ~18 €/Monat oder Max-Plan ~90 €/Monat) sowie Installation der fünf **Obsidian Skills** von Kepano (`github.com/kepano/obsidian-skills`) mittels Sonnet/YOLO-Mode ([[Claudian-Plugin, BRAT und Obsidian Skills (Kepano) für Claude Code]]) ([[10-Raw/Obsidian + Claude Code So baust du dein zweites Gehirn (Quelle).md#Das Setup|Q1]], <a href="https://www.youtube.com/watch?v=NVUCQ-pzBn4&t=720s" title="00:12:00">(V)</a>).
- **8-Ordner-Lebenszyklus:** `Kontext`, `Inbox`, `Projekte` (mit Deadline), `Bereiche` (ohne Deadline), `Ressourcen`, `Daily Notes` (per Transkriptionstool), `Archiv`, `Anhänge` (+ optional `Excalidraw`) ([[Acht-Ordner-Lebenszyklus-Struktur für Obsidian mit Claude Code]]) ([[10-Raw/Obsidian + Claude Code So baust du dein zweites Gehirn (Quelle).md#Ordnerstruktur erklärt|Q1]], <a href="https://www.youtube.com/watch?v=NVUCQ-pzBn4&t=921s" title="00:15:21">(V)</a>).
- **Onboarding-`CLAUDE.md`:** Führt durch ein 15–20-Minuten-Interview und überschreibt sich anschließend in eine permanente Systemdatei mit Sitzungsstart- (Inbox-Sortierung), Bedarfs- (letzte 2–3 Daily Notes + aktive Projekte) und Sitzungsende-Prozedur (Tageslog, Erkenntnisspeicherung, Inbox-Leerung) ([[CLAUDE.md als Verhaltensschicht für KI-Agenten]]) ([[10-Raw/Obsidian + Claude Code So baust du dein zweites Gehirn (Quelle).md#CLAUDE.md Onboarding durchführen|Q1]], <a href="https://www.youtube.com/watch?v=NVUCQ-pzBn4&t=1285s" title="00:21:25">(V)</a>).

### 3. Workflows, Compound-Effekt, Praxistipps & Design
- **Fortgeschrittene Workflows:** Weekly Review (Daily Notes + Archiv), Verarbeitung einstündiger Call-Transkripte aus der Inbox nach `Ressourcen/`, und Nutzung archivierter Projekte als Kontextvorlage ([[Drei produktive KI-Workflows im Daily-Betrieb (Weekly Review, Calls, Projektkontext)]]) ([[10-Raw/Obsidian + Claude Code So baust du dein zweites Gehirn (Quelle).md#Fortgeschrittene Workflows|Q1]], <a href="https://www.youtube.com/watch?v=NVUCQ-pzBn4&t=1605s" title="00:26:45">(V)</a>).
- **Compound-Effekt:** Entwicklung von Woche 1 (15–20 Dateien) über Monat 1 (40–60) und Monat 3 (~100 Dateien) bis Monat 6 zum übertragbaren Kontext-Asset ([[Der Compound-Effekt im KI-Wissensmanagement]]) ([[10-Raw/Obsidian + Claude Code So baust du dein zweites Gehirn (Quelle).md#Der Compound-Effekt|Q1]], <a href="https://www.youtube.com/watch?v=NVUCQ-pzBn4&t=1740s" title="00:29:00">(V)</a>).
- **5 Tipps & Design:** Klein mit 5 Dateien starten; Daily Notes (30 Sek./Tag) konsequent pflegen; nicht alles sofort migrieren; Regeln/Entscheidungen mit „Merk dir das“ sichern; `CLAUDE.md` per Chat nachschärfen; optische Struktur über Theme **AnuPuccin**, **Style Settings** (`Rainbow Style: Full`) und pfadbasierte Graph-Farbgruppen ([[Visuelle Vault-Ergonomie (AnuPuccin, Style Settings und Graph-Farbgruppen)]]) ([[10-Raw/Obsidian + Claude Code So baust du dein zweites Gehirn (Quelle).md#5 Tipps aus der Praxis|Q1]], [[10-Raw/Obsidian + Claude Code So baust du dein zweites Gehirn (Quelle).md#Obsidian Theme anpassen|Q1]], <a href="https://www.youtube.com/watch?v=NVUCQ-pzBn4&t=1841s" title="00:30:41">(V)</a>, <a href="https://www.youtube.com/watch?v=NVUCQ-pzBn4&t=1973s" title="00:32:53">(V)</a>).

## Aus dieser Quelle hervorgegangene Notizen

- [[30-Narrative/Vom leeren Chat zum kumulativen Kontext-Asset – Aufbau und Compound-Effekt mit Obsidian und Claude Code|Vom leeren Chat zum kumulativen Kontext-Asset – Aufbau und Compound-Effekt mit Obsidian und Claude Code]]
- [[40-Permanent/Der Compound-Effekt im KI-Wissensmanagement|Der Compound-Effekt im KI-Wissensmanagement]]
- [[40-Permanent/Acht-Ordner-Lebenszyklus-Struktur für Obsidian mit Claude Code|Acht-Ordner-Lebenszyklus-Struktur für Obsidian mit Claude Code]]
- [[40-Permanent/Claudian-Plugin, BRAT und Obsidian Skills (Kepano) für Claude Code|Claudian-Plugin, BRAT und Obsidian Skills (Kepano) für Claude Code]]
- [[40-Permanent/Drei produktive KI-Workflows im Daily-Betrieb (Weekly Review, Calls, Projektkontext)|Drei produktive KI-Workflows im Daily-Betrieb (Weekly Review, Calls, Projektkontext)]]
- [[40-Permanent/Visuelle Vault-Ergonomie (AnuPuccin, Style Settings und Graph-Farbgruppen)|Visuelle Vault-Ergonomie (AnuPuccin, Style Settings und Graph-Farbgruppen)]]
- Aktualisiert (Q5): [[40-Permanent/CLAUDE.md als Verhaltensschicht für KI-Agenten|CLAUDE.md als Verhaltensschicht für KI-Agenten]]
- Aktualisiert (Q2): [[40-Permanent/Referenz-Trennung zwischen Skills und Second-Brain-Kontext|Referenz-Trennung zwischen Skills und Second-Brain-Kontext]]
- Aktualisiert (Q4): [[40-Permanent/Anbieterunabhängigkeit durch lokales Second Brain|Anbieterunabhängigkeit durch lokales Second Brain]]
- Aktualisiert (Q3): [[40-Permanent/Human-in-the-Loop-Korrekturschleife und Gegenlesen bei KI-Wikis|Human-in-the-Loop-Korrekturschleife und Gegenlesen bei KI-Wikis]]
