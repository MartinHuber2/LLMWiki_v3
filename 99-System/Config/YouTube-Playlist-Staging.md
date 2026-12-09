---
type: ai_instruction
tags:
  - meta/instruction
created: 2026-12-05 09:30:00
updated: 2026-12-05 09:30:00
---
# YouTube-Playlist-Staging (`Waiting_For_Ingestion`)

> **Zweck:** Verbindliche Arbeitsanweisung für den geplanten Gemini-Task zur täglichen Übernahme neuer Videos aus einer nicht gelisteten YouTube-Playlist in den Eingangsordner `10-Raw/Waiting_For_Ingestion/` im exakten Chrome-Clipper-Format.

## 1. Ziel-Playlist
- **Playlist-URL:** `https://www.youtube.com/watch?v=AZHHoHTHsLM&list=PLcC_9DU-RBok)`
- **Verarbeitungsmodus:** Strikt sequenziell (Video für Video).

## 2. Dreistufiger Duplikat-Check (Pflicht vor Dateierstellung)
Extrahiere für jedes Video der Playlist die 11-stellige `<VIDEO_ID>` und prüfe in `LLMWiki_V4/10-Raw/Waiting_For_Ingestion/`, `LLMWiki_V4/10-Raw/` und `LLMWiki_V4/20-Literature/`, ob bereits eine Markdown-Datei mit dieser `<VIDEO_ID>` (im Dateinamen oder in den Frontmatter-Feldern `source:` bzw. `source-ref:`) existiert.
- **Treffer vorhanden:** Video kommentarlos überspringen.
- **Kein Treffer:** Weiter mit Schritt 3.

## 3. Abruf & Halluzinationsschutz
- Rufe Videotitel, Kanalname, Veröffentlichungsdatum (`YYYY-MM-DD`), vollständige Videobeschreibung, Kapitelmarken sowie das vollständige Transkript mit Zeitstempeln ab.
- **Kein Transkript verfügbar:** Lege **keine** Datei an und rekonstruiere keinen Inhalt aus dem Titel. Vermerke das übersprungene Video lediglich im Abschlussbericht.

## 4. Ausgabeformat (100 % Chrome-Clipper-Kompatibilität)
Speichere die neue Rohdatei unter `10-Raw/Waiting_For_Ingestion/<Bereinigter Videotitel ohne Doppelpunkte, Schrägstriche, Anführungszeichen oder Fragezeichen>.md` (den Zusatz ` (Quelle)` vergibt erst `ZK-ingest` bei Namenskollision).

Verwende exakt folgende Struktur:

```markdown
---
title: "<Exakter Videotitel>"
source: "https://www.youtube.com/watch?v=<VIDEO_ID>"
author:
  - "[[<Kanalname>]]"
published: <YYYY-MM-DD>
created: <HEUTIGES_DATUM_YYYY-MM-DD>
description: "<Erste ~200 Zeichen der Videobeschreibung ohne Zeilenumbrüche>"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=<VIDEO_ID>)

<Vollständige Videobeschreibung inklusive Kapitel und Links>

## Transcript

### <Kapitelüberschrift>

**M:SS** · <Vollständiger Transkript-Absatz ohne Kürzungen oder Zusammenfassungen>
```

## 5. Abschlussbericht

Gib nach Durchlauf der Playlist eine knappe Liste aus:

1. Neu in `10-Raw/Waiting_For_Ingestion/` abgelegte Dateien
2. Mangels Transkript übersprungene Videos
