---
type: permanent
tags:
  - informatik/wissensmanagement
  - informatik/softwarearchitektur
  - meta/zettelkasten
summary: Ersetzung klassischer Ordner durch typisierte YAML-Properties (inkl. verlinkter Property-Werte), das categories-Feld, dynamische Obsidian-Bases-Tabellen und Backlinks.
tier: core
Rel_AI: 1
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[File over App und flache Vault-Struktur (Kepano-Prinzip)]]"
  related:
    - "[[Composable Templates und Link-First-Mention-Strategie]]"
    - "[[Obsidian als Agenten-Backend und Frontmatter-Datenbank]]"
created: 2026-12-05 08:59:00
updated: 2026-12-05 08:59:00
status: auto
---

# Properties, Categories und Obsidian Bases als Ordnungsersatz

In einem [[File over App und flache Vault-Struktur (Kepano-Prinzip)|ordnerlosen Vault]] droht ab mehr als 20 Notizen ein unübersichtlicher Datei-Explorer. Steph Ango ersetzt Verzeichnisse deshalb durch ein dreiteiliges Metadaten- und Abfragesystem ([[10-Raw/How the CEO of Obsidian Takes his Notes (Underrated Genius) (Quelle).md#No more Folders|Q1]], <a href="https://www.youtube.com/watch?v=Dq3R3uS0sQ4&t=291s" title="00:04:51">(V)</a>):

1. **Typisierte Properties statt reiner Text:** Wie Attribute auf einem Schulbuchdeckel (Fach, Autor, Klassenstufe) werden Notizmetadaten per `---` im YAML-Frontmatter typisiert hinterlegt (Text, Zahl wie `9`, Datum) ([[10-Raw/How the CEO of Obsidian Takes his Notes (Underrated Genius) (Quelle).md#Understand Properties and Categories|Q1]], <a href="https://www.youtube.com/watch?v=Dq3R3uS0sQ4&t=348s" title="00:05:48">(V)</a>). Entscheidend ist Kepanos Praxis, **Properties selbst als Wikilinks** einzutragen — z. B. `[[Aisha]]` im Feld `people:` einer Meeting-Notiz statt bloßem Klartext ([[10-Raw/How the CEO of Obsidian Takes his Notes (Underrated Genius) (Quelle).md#Steph’s Way of Using Links|Q1]], <a href="https://www.youtube.com/watch?v=Dq3R3uS0sQ4&t=1131s" title="00:18:51">(V)</a>).
2. **`categories` + Obsidian Bases:** Über die Property `categories` (z. B. `[[meetings]]`, `[[journal]]`, `[[evergreen]]`) werden Notizen dynamischen Übersichten zugeordnet. Mithilfe von **Obsidian Bases** aggregieren zentrale Kategorie- oder Personennotizen automatisch alle verknüpften Einträge in smarten Tabellen (z. B. zeigt die `Meetings`-Notiz automatisch alle Treffen mit Datum und Ort, und die Personennotiz `Aisha` listet alle gemeinsamen Treffen tabellarisch auf) ([[10-Raw/How the CEO of Obsidian Takes his Notes (Underrated Genius) (Quelle).md#Understand Properties and Categories|Q1]], [[10-Raw/How the CEO of Obsidian Takes his Notes (Underrated Genius) (Quelle).md#Steph’s Way of Using Links|Q1]], <a href="https://www.youtube.com/watch?v=Dq3R3uS0sQ4&t=491s" title="00:08:11">(V)</a>, <a href="https://www.youtube.com/watch?v=Dq3R3uS0sQ4&t=1076s" title="00:17:56">(V)</a>).
3. **Backlinks für unidirektionale Kontext-Rückverfolgung:** Selbst wenn eine Personennotiz nicht explizit auf ein Erlebnis verlinkt, macht das **Backlinks-Panel** jede Erwähnung aus dem Ursprungskontext (z. B. einem Kinoabend) sofort navigierbar ([[10-Raw/How the CEO of Obsidian Takes his Notes (Underrated Genius) (Quelle).md#Steph’s Way of Using Links|Q1]], <a href="https://www.youtube.com/watch?v=Dq3R3uS0sQ4&t=1188s" title="00:19:48">(V)</a>).
