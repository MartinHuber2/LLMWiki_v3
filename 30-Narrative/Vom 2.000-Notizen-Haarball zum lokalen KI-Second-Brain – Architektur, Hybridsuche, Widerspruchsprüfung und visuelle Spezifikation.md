---
type: narrative
tags:
  - informatik/ki
  - informatik/ki/agenten
  - informatik/wissensmanagement
  - informatik/softwarearchitektur
summary: Wie Patrick Tlauka rund 2.000 unsortierte Obsidian-Notizen mithilfe von Superpowers, deterministischem Indexer, lokaler qmd-Hybridsuche, einem KI-gepflegten 09-Wiki mit Konfliktprüfung und ChatGPT-Mockups in ein verifizierbares lokales Second Brain mit halbiertem Token-Verbrauch verwandelt.
tier: supporting
Rel_AI: 2
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  derived_from:
    - "[[Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian]]"
  uses:
    - "[[Brain-First-Leiter und deterministische Indexierung vor KI-Nutzung]]"
    - "[[qmd als lokale Hybridsuche (Stichwort und Bedeutungskarte)]]"
    - "[[Superpowers-Entwicklungsprozess und Referenz-Trias (Baustein, Muster, Messlatte)]]"
    - "[[Widerspruchserkennung ohne Überschreiben im KI-Wiki (52-Konflikte-Test)]]"
  related:
    - "[[Fünf-Bausteine-Architektur lokaler KI-Wissenssysteme und Token-Benchmark]]"
    - "[[Fähigkeiten-zuerst-Prinzip und UI-Mockup-Workflow (Sieben Lektionen)]]"
    - "[[Einstündiger Vier-Schritte-Schnellstart ins lokale Second Brain]]"
    - "[[LLM-Wiki (Karpathy-Architektur)]]"
created: 2026-12-05 09:15:00
updated: 2026-12-05 09:15:00
status: auto
---

# Vom 2.000-Notizen-Haarball zum lokalen KI-Second-Brain – Architektur, Hybridsuche, Widerspruchsprüfung und visuelle Spezifikation

## 1. Das Haarball-Problem und der Abschied vom Tool-Denken

Mit fast 2.000 Notizen (über 4.000 Dateien) stößt ein klassischer [[Obsidian als dateibasierte Schnittstelle ohne Plugin-Zwang|Obsidian-Vault]] an drei schmerzhafte Alltagsgrenzen: Der Graph wirkt beeindruckend, ist funktional aber nur ein unlesbarer „Haarball“; reine Stichwortsuche scheitert, sobald man sich nur noch vage an eine Bedeutung statt exakter Wörter erinnert; und zwischen nie gleichzeitig geöffneten Dateien schlummern unbemerkt widersprüchliche Stände (z. B. ein altes 50-%-Strategieziel neben gegenteiligen Realwerten) ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Intro: Mein Second Brain — 2.000 Notizen als interaktive Karte|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=0s" title="00:00:00">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=60s" title="00:01:00">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=87s" title="00:01:27">(V)</a>).

Patrick Tlaukas Gegenthese lautet **[[Fähigkeiten-zuerst-Prinzip und UI-Mockup-Workflow (Sieben Lektionen)|Fähigkeiten vor Tools, Architektur vor Optik]]**: Erst wenn **Finden, direktes Lesen, automatisches Sauberbleiben, Überblick** sowie strikte **Lokalhaltung** gelöst sind, hat sich die Visualisierung ihr „Fenster“ verdient ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Intro: Mein Second Brain — 2.000 Notizen als interaktive Karte|Q9]], [[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Was das Second Brain können soll — die vier Fähigkeiten|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=170s" title="00:02:50">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=244s" title="00:04:04">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=339s" title="00:05:39">(V)</a>).

## 2. Bauprozess mit Superpowers und Referenz-Trias

Damit Claude Code nicht „mit voller Geschwindigkeit überzeugend das Falsche baut“, steuert Tlauka den Bau in **sechs Schritten** über das Skillpaket **`Superpowers`** (`github.com/obra/superpowers`): (1) manuelle bzw. KI-gestützte Ordnung des Datenfundaments in Workflow-Ordner (`Inbox`, `Daily Notes`, `Vorlagen`) und Themencluster, (2) umgekehrtes Brainstorming per Einzel-Rückfragen inklusive klarer Negativabgrenzung („keine Migration, kein neues Format“), (3) schriftliche Design-Spezifikation als verbindlicher Vertrag binnen ~30 Minuten, (4) Zerlegung in **14 testbare Aufgaben** mit hartem Abnahmekriterium, (5) schrittweise Umsetzung durch isolierte frische Subagenten ohne manuelles Code-Lesen und (6) abschließende Benchmarks ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Superpowers: Brainstorming, Spezifikation, Plan — dann erst bauen|Q9]], [[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Was das System bewusst nicht kann|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=461s" title="00:07:41">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=572s" title="00:09:32">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=601s" title="00:10:01">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=633s" title="00:10:33">(V)</a>).

Als Leitplanken ordnet Tlauka jede externe Inspiration einer klaren Rolle aus seiner **[[Superpowers-Entwicklungsprozess und Referenz-Trias (Baustein, Muster, Messlatte)|Referenz-Trias]]** zu: **`qmd`** als direkt übernommener **Baustein**, **Karpathys LLM-Wiki** sowie `gbrain`/`graphify` als **Muster** (*„Markdown bleibt einzige Wahrheit, der Graph ist abgeleitete Sicht“* — bei bewusstem Verwerfen ihres Codes) und generierte UI-Mockups als visuelle **Messlatte** (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=727s" title="00:12:07">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=791s" title="00:13:11">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=879s" title="00:14:39">(V)</a>).

## 3. Fünf Bausteine, deterministischer Indexer, qmd und Brain-First-Leiter

Die [[Fünf-Bausteine-Architektur lokaler KI-Wissenssysteme und Token-Benchmark|fünfteilige Systemarchitektur]] folgt strikter Sparsamkeit beim KI-Einsatz: KI greift nur dort ein, wo echtes Sprachverständnis nötig ist ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Die Architektur: fünf Bausteine|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=966s" title="00:16:06">(V)</a>).

1. **Workspace (`Vault` + `09 Wiki`):** Reines Markdown ohne Formatbindung (<a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=984s" title="00:16:24">(V)</a>).
2. **Deterministischer Indexer:** Ein skriptgesteuerter „Bibliothekar“ liest in Sekunden Metadaten, Links, Tags und Cluster aus und schreibt Katalog (`INDEX.md`) samt Graph-Landkarte — kostenlos, exakt reproduzierbar und streng getrennt von der Anzeige ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Der Indexer: Katalog und Landkarte, ohne KI|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1039s" title="00:17:19">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1122s" title="00:18:42">(V)</a>).
3. **`qmd`-Hybridsuche:** Tobi Lütkes Tool (`github.com/tobi/qmd`) kombiniert Stichwortsuche mit einer lokalen „Bedeutungskarte“ über **drei kleine Lokalmodelle (< 3 GB)**: Query-Expander, Embedding-Modell und Reranker — sodass *„Untertitel“* unmittelbar *„Captions“* findet, komplett ohne Cloud-Transfer oder API-Token ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#qmd: lokale Hybridsuche — Stichwort plus Bedeutung|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1206s" title="00:20:06">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1261s" title="00:21:01">(V)</a>).
4. **Claude + Brain-First-Leiter:** Die [[CLAUDE.md als Verhaltensschicht für KI-Agenten|`CLAUDE.md`]] erzwingt die fünfstufige **[[Brain-First-Leiter und deterministische Indexierung vor KI-Nutzung|Brain-First-Leiter]]** (`INDEX.md` → `09 Wiki` → `qmd`-Trefferliste ohne Dateiöffnung → genau eine Datei & Sektion → Antwort) ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Claude selbst und die Brain-First-Leiter|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1359s" title="00:22:39">(V)</a>).
5. **Optionale Read-Only-Web-App:** Liegt ganz am Rand; ergänzt Systemschichten außerhalb des Obsidian-Vaults (Skills, Memory, Connectors) sowie einen schnellen 2-Modell-Suchflug in rund 2 Sekunden CPU-Zeit ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Die Optik: ChatGPT-Mockups und Claude Code|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2296s" title="00:38:16">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2426s" title="00:40:26">(V)</a>).

## 4. Praxisbeweise: 52 Konflikte & 50 % weniger Token

Im Live-Stresstest pflegt Claude Code den Bereich **`09 Wiki`** anhand einer **`schema.md`** völlig autonom (menschliches Schreibverbot + lückenlose Laufprotokollierung): Eine Falle mit **3 eingebauten Falschaussagen** plus einer harmlosen Bestätigung wurde zu **100 % präzise differenziert** — ohne jemals stillschweigend zu überschreiben; beim Durchlauf über den realen Gesamtbestand deckte das Wiki zudem **52 verborgene Konflikte** auf, die erst der Nutzer in den Primärquellen auflöst (*„Quelle reparieren, nicht Warnhinweis — Claude entschieden, so gilt es“*) ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Praxistest: Wiki-Ingest live mit versteckten Fehlern|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1718s" title="00:28:38">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1812s" title="00:30:12">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1888s" title="00:31:28">(V)</a>).

Der quantitative **5-Fragen-Alltagsbenchmark** zeigte bei beiderseits 5/5 korrekten Antworten **~50 % weniger Token** und **~40 % weniger Zeit**, weil Suchschritte von langwierigen Kontext-Iterationen (>500.000 Token beim Extremfall) auf zwei gezielte Schritte (~1/3 der Kosten) schrumpften ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Der Benchmark: 50 Prozent weniger Token|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1970s" title="00:32:50">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2000s" title="00:33:20">(V)</a>).

## 5. UI über ChatGPT-Mockups und der einstündige Einstieg

Beim Bau der Visualisierung verhinderte erst der Wechsel von vagen Textbeschreibungen zur **Zwei-KI-Referenzkette** — Zielbilder (Globus, Cluster, Ringstruktur, Ebenenansicht) mit der ChatGPT-Bildengine erzeugen, dann durch Claude Code Schritt für Schritt gegen Browser-Abnahme umsetzen lassen — weiteres Herumraten ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Die Optik: ChatGPT-Mockups und Claude Code|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2123s" title="00:35:23">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2266s" title="00:37:46">(V)</a>). Für Nachbauer fasst Tlauka alles in **[[Fähigkeiten-zuerst-Prinzip und UI-Mockup-Workflow (Sieben Lektionen)|sieben Lektionen]]** und einem **[[Einstündiger Vier-Schritte-Schnellstart ins lokale Second Brain|einstündigen 4-Schritte-Schnellstart]]** ohne eigene Programmierarbeit zusammen — Cluster ordnen, `INDEX.md` generieren, `qmd` installieren, Brain-First-Regeln in `CLAUDE.md` kopieren ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Dein Einstieg: vier Schritte in einer Stunde|Q9]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2577s" title="00:42:57">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=2630s" title="00:43:50">(V)</a>).
