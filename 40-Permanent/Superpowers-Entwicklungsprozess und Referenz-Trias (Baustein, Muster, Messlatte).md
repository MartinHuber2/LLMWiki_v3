---
type: permanent
tags:
  - informatik/softwarearchitektur
  - informatik/ki/agenten
summary: Strukturierter 6-Schritte-Bauprozess mit dem Claude-Code-Skillpaket Superpowers (Clusterung, Reverse-Brainstorming, schriftliche Spezifikation, 14-Task-Plan mit Tests, Subagenten-Bau, Benchmark) sowie die drei Referenzrollen Baustein, Muster und Messlatte.
tier: core
Rel_AI: 2
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[Fähigkeiten-zuerst-Prinzip und UI-Mockup-Workflow (Sieben Lektionen)]]"
  related:
    - "[[Fünf-Bausteine-Architektur lokaler KI-Wissenssysteme und Token-Benchmark]]"
    - "[[qmd als lokale Hybridsuche (Stichwort und Bedeutungskarte)]]"
    - "[[LLM-Wiki (Karpathy-Architektur)]]"
    - "[[Brain-First-Leiter und deterministische Indexierung vor KI-Nutzung]]"
created: 2026-12-05 09:15:00
updated: 2026-12-05 09:15:00
status: auto
---

# Superpowers-Entwicklungsprozess und Referenz-Trias (Baustein, Muster, Messlatte)

Der größte Produktivitätsfehler beim KI-gestützten Softwarebau ist laut Patrick Tlauka (2026), wenn die KI ohne vertraglich geklärte Anforderungen „mit voller Geschwindigkeit überzeugend das Falsche baut“ ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Superpowers: Brainstorming, Spezifikation, Plan — dann erst bauen|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=461s" title="00:07:41">(V)</a>). Als Gegenmittel strukturiert er die Entwicklung über das Claude-Code-Skillpaket **`Superpowers`** (`github.com/obra/superpowers`) und ein klares Rollenmodell für externe Vorbilder ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Der Prozess: sechs Schritte mit Claude Code|Q9]], [[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Referenzen: Baustein, Muster, Messlatte|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=408s" title="00:06:48">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=727s" title="00:12:07">(V)</a>).

## Sechs Schritte mit Superpowers (Schritte 2–5)

1. **Datenordnung als Fundament (Ordnen & Clustern):** Noch vor dem ersten Code werden alle Notizen in Workflow-Ordner (`Inbox`, `Daily Notes`, `Vorlagen`) und inhaltliche Themencluster sortiert ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Superpowers: Brainstorming, Spezifikation, Plan — dann erst bauen|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=489s" title="00:08:09">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=514s" title="00:08:34">(V)</a>).
2. **Umgekehrtes Brainstorming ohne Code:** Nicht der Mensch fragt die KI, sondern Claude Code stellt gezielt je eine Architekturentscheidung zur Abstimmung — explizit inklusive Negativabgrenzung (*„Was das System bewusst nicht kann“*: keine Datenmigration, kein neues Dateiformat, kein blindes Umschichten); in dieser Phase entsteht noch keine einzige Zeile Code ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Superpowers: Brainstorming, Spezifikation, Plan — dann erst bauen|Q9]], [[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Was das System bewusst nicht kann|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=532s" title="00:08:52">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=560s" title="00:09:20">(V)</a>).
3. **Schriftliche Design-Spezifikation als Vertrag (~30 Minuten):** Alle Entscheidungen fließen in ein abschnittsweise freigegebenes Design-Dokument; im Streitfall gilt allein diese Spezifikation statt Erinnerung oder KI-Interpretation ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Was das System bewusst nicht kann|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=572s" title="00:09:32">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=586s" title="00:09:46">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=601s" title="00:10:01">(V)</a>).
4. **Testgetriebener Aufgabenplan:** Claude zerlegt die Spezifikation in atomare Teilaufgaben (**14 Kernaufgaben** beim Gesamtprojekt, 4 Teilaufgaben etwa beim Indexer), jede zwingend versehen mit einem **Test** und einem **prüfbaren Fertigkriterium** (z. B. *„Suche liefert zu Frage X exakt Datei Y“*) ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Was das System bewusst nicht kann|Q9]], [[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Der Indexer: Katalog und Landkarte, ohne KI|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=601s" title="00:10:01">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1158s" title="00:19:18">(V)</a>).
5. **Isolierter Subagenten-Bau ohne manuelles Code-Lesen:** Für jede Aufgabe startet ein frischer Subagent mit minimalem Kontext; Tlauka liest dabei keine Zeile Code selbst, sondern prüft ausschließlich Testlauf und Abnahmekriterium, bevor der nächste Task startet ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Was das System bewusst nicht kann|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=633s" title="00:10:33">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=657s" title="00:10:57">(V)</a>).
6. **Quantitativer Praxistest & Benchmark:** Statt subjektivem Eindruck („schön reden“) entscheidet eine systematische Überprüfung gegen echte Alltagsfragen und versteckte Fehler ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Was das System bewusst nicht kann|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=665s" title="00:11:05">(V)</a>).

## Die Referenz-Trias: Baustein, Muster, Messlatte

Damit die KI während Brainstorming und UI-Bau weiß, was technisch trägt und gestalterisch überzeugt, vergibt Tlauka für jede Referenz genau eine von drei Rollen statt blindem Kopieren ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Referenzen: Baustein, Muster, Messlatte|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=727s" title="00:12:07">(V)</a>):

| Rolle | Bedeutung | Konkretes Vorbild im Projekt | Quelle |
| :--- | :--- | :--- | :--- |
| **Baustein** | Fertige Komponente direkt einbauen, nichts neu erfinden | [[qmd als lokale Hybridsuche (Stichwort und Bedeutungskarte)|`qmd`]] für die lokale Hybridsuche | [[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Referenzen: Baustein, Muster, Messlatte|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=741s" title="00:12:21">(V)</a> |
| **Muster** | Architekturprinzip übernehmen, Code verwerfen | [[LLM-Wiki (Karpathy-Architektur)|Karpathys LLM-Wiki]] sowie der Grundsatz aus `gbrain` & `graphify`: Markdown bleibt Wahrheit, der Graph ist abgeleitete Sicht | [[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Referenzen: Baustein, Muster, Messlatte|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=791s" title="00:13:11">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=879s" title="00:14:39">(V)</a> |
| **Messlatte** | Weder Code noch Konzept übernehmen, sondern reiner visueller Qualitätsmaßstab | Per ChatGPT-Bildengine erzeugte Ziel-Mockups (Cluster-Welten, Ringstruktur, Hover-Graph) | [[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Referenzen: Baustein, Muster, Messlatte|Q9]], [[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Die Optik: ChatGPT-Mockups und Claude Code|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=839s" title="00:13:59">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2266s" title="00:37:46">(V)</a> |

Auch das bewusste Verwerfen fremder Codebasen (wie `gbrain` oder `graphify`, sobald sie nicht zur eigenen Zielvorstellung passen) gilt dabei ausdrücklich als produktives Recherche-Ergebnis ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Referenzen: Baustein, Muster, Messlatte|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=888s" title="00:14:48">(V)</a>).
