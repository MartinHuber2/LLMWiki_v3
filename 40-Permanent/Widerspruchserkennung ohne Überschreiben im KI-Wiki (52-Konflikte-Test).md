---
type: permanent
tags:
  - informatik/ki
  - informatik/wissensmanagement
summary: Auditierbare Widerspruchs- und Konflikterkennung beim Wiki-Ingest (09 Wiki mit schema.md und menschlichem Schreibverbot), die in einer gestellten Falle 3/3 Fehler abfing und im echten Bestand 52 Konfliktstellen aufdeckte — ohne jemals selbst zu überschreiben.
tier: core
Rel_AI: 2
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[LLM-Wiki (Karpathy-Architektur)]]"
    - "[[Single Source of Truth für Zahlen und Regeln im Wiki]]"
  related:
    - "[[Halluzinationsverfestigung in LLM-Wikis]]"
    - "[[Human-in-the-Loop-Korrekturschleife und Gegenlesen bei KI-Wikis]]"
    - "[[Institutionelle vs. Individuelle KI (Business-First-Regel gegen Sycophancy)]]"
created: 2026-12-05 09:15:00
updated: 2026-12-05 09:15:00
status: auto
---

# Widerspruchserkennung ohne Überschreiben im KI-Wiki (52-Konflikte-Test)

Eines der vier zentralen Fähigkeiten-Ziele in Patrick Tlaukas Second Brain (2026) ist **„Sauber bleiben“**: Duplikate, veraltete Stände und stille Widersprüche zwischen verstreuten Notizen sollen automatisch auffallen ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Intro: Mein Second Brain — 2.000 Notizen als interaktive Karte|Q9]], [[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Was das Second Brain können soll — die vier Fähigkeiten|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=155s" title="00:02:35">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=306s" title="00:05:06">(V)</a>). Da ein System genau dann nach rund drei Wochen scheitert, wenn der Mensch die Pflege selbst übernehmen muss, folgt Tlauka [[LLM-Wiki (Karpathy-Architektur)|Karpathys Wiki-Muster]] in einem eigenen Ordner **`09 Wiki`** ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Praxistest: Wiki-Ingest live mit versteckten Fehlern|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1519s" title="00:25:19">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1545s" title="00:25:45">(V)</a>).

## Architektur und menschliches Schreibverbot

In **`09 Wiki`** gilt strikte Gewaltenteilung ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Praxistest: Wiki-Ingest live mit versteckten Fehlern|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1558s" title="00:25:58">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1619s" title="00:26:59">(V)</a>):
- **Kein einziger Text vom Menschen:** Der Nutzer fasst `09 Wiki` schreibend nie an; allein der KI-Bibliothekar (aufrufbar im Terminal, in der Claude-Code-App oder über Cowork/App-Oberflächen) arbeitet Quellen ein, aktualisiert betroffene Seiten, legt fehlende an und vernetzt alles quer über jede einzelne Sitzung hinweg (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1590s" title="00:26:30">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1666s" title="00:27:46">(V)</a>).
- **Schema und lückenlose Protokollierung:** Strukturvorgaben stehen in einer eigenen **`schema.md`**; zusätzlich wird jeder Ingest-Durchlauf mit Zeitstempel, verarbeiteter Quelle und geänderten Seiten protokolliert (Unterschied zwischen einem System, dem man blind glauben muss, und einem überprüfbaren System) (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1619s" title="00:26:59">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1919s" title="00:31:59">(V)</a>).

## Live-Stresstest: 3/3 Fallen gefangen und 52 echte Konflikte

Zur Validierung testete Tlauka das Ingest-Verhalten zunächst mit einer präparierten Inbox-Notiz, die vier Aussagen enthielt ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Praxistest: Wiki-Ingest live mit versteckten Fehlern|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1718s" title="00:28:38">(V)</a>):
1. Behauptung, die Bedeutungssuche sende Notizen an einen Cloud-Dienst → auf der [[qmd als lokale Hybridsuche (Stichwort und Bedeutungskarte)|qmd]]-Seite als Widerspruch gegen die lokale Architektur markiert (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1743s" title="00:29:03">(V)</a>).
2. Behauptung, der [[Fünf-Bausteine-Architektur lokaler KI-Wissenssysteme und Token-Benchmark|Benchmark]] hätte nichts gebracht → mit den konkreten Messwerten als Gegenbeleg markiert (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1754s" title="00:29:14">(V)</a>).
3. Empfehlung, das Wiki von Hand zu pflegen → auf zwei Seiten markiert, da es das Grundprinzip von `09 Wiki` verletzt (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1754s" title="00:29:14">(V)</a>).
4. Harmlose vierte Aussage (*„mehr Quellen einarbeiten“*) → **nicht** als Fehler fehlalarmiert, sondern normal als Bestätigung eingearbeitet (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1777s" title="00:29:37">(V)</a>).

Beim anschließenden Einlesen des realen ~2.000-Notizen-Bestands deckte das System **52 echte Konfliktstellen** auf — darunter echte Widersprüche, veraltete Stände sowie Soll-Ist-Vermischungen, etwa ein altes 50-%-Watchtime-Ziel in der Kanalstrategie neben deutlich abweichenden realen Auswertungen in zwei nie gleichzeitig geöffneten Dateien ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Praxistest: Wiki-Ingest live mit versteckten Fehlern|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1812s" title="00:30:12">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1840s" title="00:30:40">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1875s" title="00:31:15">(V)</a>).

## Entscheidungsregel: Quelle zuerst reparieren

Die wichtigste Design-Eigenschaft gegen [[Halluzinationsverfestigung in LLM-Wikis|eigenmächtige Halluzinationen]] liegt im **Nicht-Überschreiben**: Der Agent entscheidet nie selbst, wer recht hat, sondern platziert einen sichtbaren Hinweis-Kasten mit beiden Aussagen, ihren jeweiligen Quellen und dem Auftrag an den Menschen (*„Patrick entscheidet“*) ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Praxistest: Wiki-Ingest live mit versteckten Fehlern|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1777s" title="00:29:37">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1809s" title="00:30:09">(V)</a>). Die Auflösung folgt danach einer festen Reihenfolge (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1888s" title="00:31:28">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1919s" title="00:31:59">(V)</a>):
1. **Primärquelle präzisieren** (z. B. Zielwert vs. Ist-Stand im Strategiedokument explizit trennen — niemals bloß den Warnkasten im Wiki löschen, da der Konflikt beim nächsten Ingest sofort wieder aufträte).
2. **Freigabe an Claude** (*„entschieden, so gilt es“*): Das Wiki aktualisiert den Stand, entfernt den Kasten und schreibt die Klärung fest ins Protokoll.
