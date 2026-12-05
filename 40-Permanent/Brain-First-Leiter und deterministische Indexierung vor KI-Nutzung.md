---
type: permanent
tags:
  - informatik/ki/agenten
  - informatik/wissensmanagement
  - informatik/softwarearchitektur
summary: Zweistufige Effizienzarchitektur nach Patrick Tlauka, bei der ein deterministischer Code-Indexer den Vault vorab kartiert und Claude Code über die fünfstufige Brain-First-Leiter (INDEX.md → Wiki → qmd → eine Datei → Antwort) Token-Explosionen verhindert.
tier: core
Rel_AI: 1
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[CLAUDE.md als Verhaltensschicht für KI-Agenten]]"
    - "[[qmd als lokale Hybridsuche (Stichwort und Bedeutungskarte)]]"
    - "[[Deterministische API-Kollektoren statt probabilistischer KI-Datenerfassung]]"
  related:
    - "[[Fünf-Bausteine-Architektur lokaler KI-Wissenssysteme und Token-Benchmark]]"
    - "[[Selbstverbessernde Agenten-Workflows durch Vault-Map und Findings-Dateien]]"
    - "[[Die drei Säulen eines Obsidian-Backends]]"
created: 2026-12-05 09:15:00
updated: 2026-12-05 09:15:00
status: auto
---

# Brain-First-Leiter und deterministische Indexierung vor KI-Nutzung

Um den [[Fünf-Bausteine-Architektur lokaler KI-Wissenssysteme und Token-Benchmark|Token-Verbrauch]] in großen Wissensbeständen (rund 2.000 Notizen / über 4.000 Dateien) von der Vault-Größe zu entkoppeln, trennt Patrick Tlauka (2026) deterministische Strukturaufbereitung strikt vom probabilistischen Sprachmodell-Einsatz ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Intro: Mein Second Brain — 2.000 Notizen als interaktive Karte|Q9]], [[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Die Architektur: fünf Bausteine|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=0s" title="00:00:00">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=966s" title="00:16:06">(V)</a>).

## Deterministischer Indexer ohne KI

Ein klassisches Skript (ohne Sprachmodell) durchläuft als „Bibliothekar“ in Sekunden alle Markdown-Dateien und extrahiert rein strukturelle Metadaten: Dateinamen, `[[Wikilinks]]`, `#Tags`, Frontmatter-Felder und Themencluster ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Der Indexer: Katalog und Landkarte, ohne KI|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1039s" title="00:17:19">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1061s" title="00:17:41">(V)</a>). Daraus erzeugt der Indexer eine **Landkartendatei** für die [[Fünf-Bausteine-Architektur lokaler KI-Wissenssysteme und Token-Benchmark|Web-App]] sowie den kompakten Katalog **`INDEX.md`** (ein paar hundert Zeilen, je eine Zeile pro Thema mit Ablagepfad) ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Der Indexer: Katalog und Landkarte, ohne KI|Q9]], [[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Claude selbst und die Brain-First-Leiter|Q9]], [[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Dein Einstieg: vier Schritte in einer Stunde|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1359s" title="00:22:39">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2592s" title="00:43:12">(V)</a>).

Für den Indexer galten drei vorab spezifizierte Regeln, entstanden in vier getesteten Einzelaufgaben via [[Superpowers-Entwicklungsprozess und Referenz-Trias (Baustein, Muster, Messlatte)|Superpowers]] ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Der Indexer: Katalog und Landkarte, ohne KI|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1122s" title="00:18:42">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1158s" title="00:19:18">(V)</a>):
1. **Markdown bleibt einzige Wahrheit** — der Indexer liest nur aus Dateien und erfindet keine eigene Datenbankwahrheit.
2. **Abgeleitete Sicht** — Landkarte und Katalog sind vollständig regenerierbare Caches.
3. **Strikte Trennung von Auslesen und Anzeigen** — Darstellung (Web-App) und Extraktion (Indexer) bleiben entkoppelt (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1136s" title="00:18:56">(V)</a>).

Im Vergleich zu einer KI-Auswertung ist jeder Lauf in Sekunden abgeschlossen, kostet null API-Token und liefert bei identischer Datengrundlage **100 % reproduzierbare Ergebnisse** — ein Prinzip analog zu [[Deterministische API-Kollektoren statt probabilistischer KI-Datenerfassung]] ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Der Indexer: Katalog und Landkarte, ohne KI|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1092s" title="00:18:12">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1099s" title="00:18:19">(V)</a>).

## Die fünfstufige Brain-First-Leiter in CLAUDE.md

In der [[CLAUDE.md als Verhaltensschicht für KI-Agenten|`CLAUDE.md`]] erzwingt Tlauka bei jeder Wissensfrage eine strikte **Suchleiter** statt blindem Ordnerdurchsuchen ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Claude selbst und die Brain-First-Leiter|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1338s" title="00:22:18">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1359s" title="00:22:39">(V)</a>):

1. **`INDEX.md` lesen:** Steht die relevante Quelle im kompakten Katalog, wird direkt und ausschließlich diese geöffnet.
2. **Wiki (`09 Wiki`) prüfen:** Nachsehen, ob das gesuchte Wissen dort bereits verdichtet vorliegt (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1364s" title="00:22:44">(V)</a>).
3. **`qmd`-Hybridsuche abfragen:** Kandidaten per [[qmd als lokale Hybridsuche (Stichwort und Bedeutungskarte)|lokaler Hybridsuche]] prüfen, **ohne Dateien vorab zu öffnen** (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1364s" title="00:22:44">(V)</a>).
4. **Genau eine Datei öffnen:** Nur die beste Trefferdatei wird geöffnet und daraus ausschließlich die relevante Sektion gelesen (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1372s" title="00:22:52">(V)</a>).
5. **Antworten:** Erst nach diesem Pfad erfolgt die Antwort — kein unkontrolliertes Durchsuchen ganzer Ordnerstrukturen.

Auf diese Weise lädt Claude pro Frage nur den schmalen Katalog plus wenige tausend Token gezielten Inhalts statt großer Verzeichnisbäume ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Claude selbst und die Brain-First-Leiter|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1404s" title="00:23:24">(V)</a>).
