---
type: permanent
tags:
  - informatik/softwarearchitektur
  - informatik/ki
summary: Methodisches Destillat von Patrick Tlaukas Second-Brain-Projekt: Erst Fähigkeiten definieren, Design-Fehler bei Textbeschreibungen durch ChatGPT-Zielbilder als Referenz-Mockups vermeiden und sieben allgemeingültige KI-Baugesetze anwenden.
tier: core
Rel_AI: 4
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  related:
    - "[[Superpowers-Entwicklungsprozess und Referenz-Trias (Baustein, Muster, Messlatte)]]"
    - "[[Fünf-Bausteine-Architektur lokaler KI-Wissenssysteme und Token-Benchmark]]"
    - "[[Einstündiger Vier-Schritte-Schnellstart ins lokale Second Brain]]"
    - "[[Custom-Frontends und Action-Dashboards auf Obsidian-Basis]]"
created: 2026-12-05 09:15:00
updated: 2026-12-05 09:15:00
status: auto
---

# Fähigkeiten-zuerst-Prinzip und UI-Mockup-Workflow (Sieben Lektionen)

## Fähigkeiten-zuerst statt Tool-Hype

Bevor ein einziges Werkzeug installiert wird, rät Patrick Tlauka (2026) zu zehn Minuten Anforderungsdefinition nach **Fähigkeiten statt Features oder Tools** ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Was das Second Brain können soll — die vier Fähigkeiten|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=244s" title="00:04:04">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=353s" title="00:05:53">(V)</a>). Sein eigenes Zielbild umfasst vier Fähigkeiten plus eine Nebenbedingung ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Intro: Mein Second Brain — 2.000 Notizen als interaktive Karte|Q9]], [[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Was das Second Brain können soll — die vier Fähigkeiten|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=148s" title="00:02:28">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=276s" title="00:04:36">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=306s" title="00:05:06">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=316s" title="00:05:16">(V)</a>):
1. **Finden:** Jede Information sekundenschnell wiederfinden, auch wenn nur noch eine vage Vorstellung vom Thema existiert.
2. **Lesen:** Gefundene Notizen direkt im selben System ohne App-Wechsel öffnen.
3. **Sauber bleiben:** Duplikate, veraltete Stände und Widersprüche systematisch aufdecken.
4. **Überblick:** Zustand des Gesamtsystems auf einen Blick — bewusst an vierter Stelle nach dem Funktionsfundament ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Intro: Mein Second Brain — 2.000 Notizen als interaktive Karte|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=177s" title="00:02:57">(V)</a>).
5. **Lokal-Garantie:** Persönliche Notizen bleiben vollständig auf dem eigenen Rechner (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=339s" title="00:05:39">(V)</a>).

## Der UI-Mockup-Workflow: Zwei-KI-Arbeitsteilung statt Text-Raten

Der stundenraubende Hauptfehler beim Oberflächendesign bestand darin, ästhetische Wünsche rein verbal in Prompts zu beschreiben (*„mach es dichter, 3D-Effekt, mehr Tiefe, weniger Glow“*), was Claude Code in ein frustrierendes Ratespiel zwang ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Die Optik: ChatGPT-Mockups und Claude Code|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2070s" title="00:34:30">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2080s" title="00:34:40">(V)</a>). Die Lösung war eine gezielte **Arbeitsteilung zweier KIs** ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Die Optik: ChatGPT-Mockups und Claude Code|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2123s" title="00:35:23">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2470s" title="00:41:10">(V)</a>):
- **Zielbild per Bild-KI (ChatGPT + Pinterest-Anregungen wie *„Wissensgraph“* / *„Big Data Cloud“*):** Generierung konkreter Mockups (Globus-Ansicht, räumlich getrennte Cluster-Kugeln proportional zum Ordnerumfang mit Hover-only-Kanten, Ringstruktur um das Claude-Code-Maskottchen mit `CLAUDE.md`-Kern / Wissensring / externen Diensten + ruhigem Seitenpanel sowie Ebenenansicht) (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2154s" title="00:35:54">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2203s" title="00:36:43">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2225s" title="00:37:05">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2235s" title="00:37:15">(V)</a>).
- **Umsetzung per Code-KI (Claude Code):** Das generierte Bild dient als exakte Bauvorlage; umgesetzt wird strikt in kleinen Schritten mit direkter Browser-Abnahme vor dem nächsten Schritt — womit ganze Graph-Ansichten in Minuten standen (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2235s" title="00:37:15">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2266s" title="00:37:46">(V)</a>).

## Die sieben Projekt-Lektionen

Zusammenfassend formuliert Tlauka sieben Prinzipien für KI-gestützten Systembau ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Sieben Lektionen aus dem Projekt|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2501s" title="00:41:41">(V)</a>):
1. **Referenzen schlagen Beschreibungen** — sowohl technisch als auch optisch.
2. **Kleine Schritte mit Abnahme** — nie alles auf einmal bauen lassen.
3. **Entscheiden vor Bauen** — die schriftliche Spezifikation dient als Vertrag.
4. **Deterministisch, wo es geht** — KI nur dort einsetzen, wo echtes Verstehen nötig ist (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2532s" title="00:42:12">(V)</a>).
5. **Markdown bleibt die einzige Wahrheit** — keine Datenbank, kein Formatgefängnis (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2541s" title="00:42:21">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2547s" title="00:42:27">(V)</a>).
6. **Jede Behauptung braucht einen Prüfpunkt** — nur ein Benchmark belegt realen Nutzen (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2547s" title="00:42:27">(V)</a>).
7. **Der Mensch entscheidet, die KI liefert** — bei Brainstorming, Wiki-Konflikten und Optikschritten trifft nicht die KI die Entscheidung, sondern sie macht Entscheidungen überhaupt erst präzise möglich (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2547s" title="00:42:27">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2661s" title="00:44:21">(V)</a>).
