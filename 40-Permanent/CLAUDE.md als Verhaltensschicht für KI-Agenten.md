---
type: permanent
tags:
  - informatik/ki/agenten
  - informatik/wissensmanagement
  - meta/instruction
summary: Zentrale Regeldatei in einem LLM-Wiki, die Aufbau, Lese-/Schreibregeln und Ingest-Prozeduren festlegt und so einen unstrukturierten Chatbot in einen disziplinierten Wiki-Kurator verwandelt.
tier: core
Rel_AI: 2
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  related:
    - "[[LLM-Wiki (Karpathy-Architektur)]]"
    - "[[Open Knowledge Format (OKF)]]"
    - "[[Obsidian als dateibasierte Schnittstelle ohne Plugin-Zwang]]"
    - "[[Human-in-the-Loop-Korrekturschleife und Gegenlesen bei KI-Wikis]]"
    - "[[Anbieterunabhängigkeit durch lokales Second Brain]]"
    - "[[Institutionelle vs. Individuelle KI (Business-First-Regel gegen Sycophancy)]]"
    - "[[Brain-First-Leiter und deterministische Indexierung vor KI-Nutzung]]"
created: 2026-12-05 08:42:00
updated: 2026-12-05 09:15:00
status: auto
---

# CLAUDE.md als Verhaltensschicht für KI-Agenten

Die Datei **`CLAUDE.md`** bildet in der dreischichtigen [[LLM-Wiki (Karpathy-Architektur)|LLM-Wiki-Architektur]] die zentrale Verhaltens- und Regeldatei — laut Marc De Fanti die „wichtigste Datei von allen“ ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Die drei Schichten und Googles OKF-Standard|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=215s" title="00:03:35">(V)</a>).

**Kausalität:** Dass ein KI-Agent lokale Markdown-Dateien lesen und schreiben kann ([[Obsidian als dateibasierte Schnittstelle ohne Plugin-Zwang]]), erzeugt allein noch keinen Wissensschatz. Ohne explizite Verhaltensregeln produziert ein frei schreibender Agent lediglich unstrukturierten **Datenmüll** ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Obsidian als Wissensdatenbank für KI-Agenten|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=28s" title="00:00:28">(V)</a>). Erst `CLAUDE.md` legt verbindlich fest, wie das Wiki strukturiert ist (z. B. nach dem [[Open Knowledge Format (OKF)]]), wie Quellen eingelesen werden, wo Dateien landen und wann bestehende Notizen statt Neuanlagen aktualisiert werden ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Obsidian als Wissensdatenbank für KI-Agenten|Q1]], [[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Die drei Schichten und Googles OKF-Standard|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=215s" title="00:03:35">(V)</a>).

Ohne diese Steuerungsdatei hat man lediglich einen Chatbot; mit ihr entsteht ein disziplinierter Kurator ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Die drei Schichten und Googles OKF-Standard|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=220s" title="00:03:40">(V)</a>). Trotz des Namens ist die Datei agentenübergreifend einsetzbar — auch andere Agenten wie Codex oder ein Hermes-Agent können sie direkt auslesen und befolgen; bei ChatGPT Codex wird das Konventions-Pendant häufig direkt als **`AGENTS.md`** benannt ([[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Die drei Schichten und Googles OKF-Standard|Q1]], [[10-Raw/LLM Wiki in Obsidian Ohne das wird es Datenmüll (Quelle).md#Wissen einlesen und die ehrlichen Nachteile|Q1]], <a href="https://www.youtube.com/watch?v=7rXwA_1Ye5c&t=670s" title="00:11:10">(V)</a>; [[10-Raw/SO baust du dir ein SECOND BRAIN 🧠 mit KI (6 Schritte) (Quelle).md|Q2]], <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=222s" title="00:03:42">(V)</a>).

Wichtig für den produktiven Betrieb ist, dass diese „Betriebsanleitung“ **nicht in Stein gemeißelt** bleibt, sondern über [[Human-in-the-Loop-Korrekturschleife und Gegenlesen bei KI-Wikis|Korrekturen im Chat]] laufend weiterentwickelt wird — etwa durch Ergänzen einer expliziten Widerspruchsregel (KI meldet divergierende Angaben zur Klärung) oder durch Stil- und Präferenzseiten (z. B. E-Mail-Regeln ohne Floskeln) ([[10-Raw/SO baust du dir ein SECOND BRAIN 🧠 mit KI (6 Schritte) (Quelle).md|Q2]], <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=245s" title="00:04:05">(V)</a>, <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=469s" title="00:07:49">(V)</a>). Dadurch begründet sie zugleich die [[Anbieterunabhängigkeit durch lokales Second Brain|Unabhängigkeit vom einzelnen KI-Anbieter]] ([[10-Raw/SO baust du dir ein SECOND BRAIN 🧠 mit KI (6 Schritte) (Quelle).md|Q2]], <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=89s" title="00:01:29">(V)</a>).

In größeren Setups skaliert dieses Muster **hierarchisch pro Ordner**: Eric Michaud platziert nicht nur im Vault-Root, sondern an der Spitze **jedes Ordners** eine eigene `AGENTS.md` als lokale Betriebsanleitung für diese Sektion (erlaubte vs. verbotene Zugriffe gemäß [[Vault-Trennung in Human vs. Machine]], lokale Workflows) — sodass ein Agent sich mithilfe einer [[Selbstverbessernde Agenten-Workflows durch Vault-Map und Findings-Dateien|Vault-Map]] gezielt nur den für seine aktuelle Aufgabe relevanten Kontext lädt ([[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#Should AI edit your notes? Split your vault: human vs machine|Q3]], [[10-Raw/Build an Obsidian BACKEND Not a Second Brain! (Quelle).md#How AI agents get better every run (vault map + findings)|Q3]], <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=132s" title="00:02:12">(V)</a>, <a href="https://www.youtube.com/watch?v=4z2i6UsQG1k&t=285s" title="00:04:45">(V)</a>).

Ben AI (Tip #4, #7 & #18) formuliert dazu verbindliche Best Practices aus über 500 Setups ([[10-Raw/18 Tips to Set Up Your Ultimate AI Second Brain for 2027 (Quelle).md#Tip #4|Q4]], <a href="https://www.youtube.com/watch?v=pXHpUyC54uQ&t=390s" title="00:06:30">(V)</a>):
- **Einheitliche Benennung & Kollisionswarnung:** Statt `CLAUDE.md` empfiehlt sich anbieterübergreifend **`AGENTS.md`**. Wichtig: **Niemals beide Dateien parallel im Ordner behalten**, da Claude Code bei Existenz einer `CLAUDE.md` die `AGENTS.md` überspringt ([[10-Raw/18 Tips to Set Up Your Ultimate AI Second Brain for 2027 (Quelle).md#Tip #4|Q4]], <a href="https://www.youtube.com/watch?v=pXHpUyC54uQ&t=455s" title="00:07:35">(V)</a>).
- **„Map, not a manual“ & < 200 Zeilen:** Kern der `AGENTS.md` ist eine kompakte **Routing-Tabelle** (Ordner → Inhalt → Wann laden → Ablageziel) statt Volltext-Wissen; gemäß Anthropic-Empfehlung bleibt sie unter **200 Zeilen**, ergänzt um kleine `sub-AGENTS.md`-Indexdateien in großen Unterordnern ([[10-Raw/18 Tips to Set Up Your Ultimate AI Second Brain for 2027 (Quelle).md#Tip #4|Q4]], [[10-Raw/18 Tips to Set Up Your Ultimate AI Second Brain for 2027 (Quelle).md#Tip #7|Q4]], <a href="https://www.youtube.com/watch?v=pXHpUyC54uQ&t=426s" title="00:07:06">(V)</a>, <a href="https://www.youtube.com/watch?v=pXHpUyC54uQ&t=650s" title="00:10:50">(V)</a>).
- **Wahrheits- statt Gefälligkeits-Regel:** Eine explizite [[Institutionelle vs. Individuelle KI (Business-First-Regel gegen Sycophancy)|Business-First-Direktive]] in `AGENTS.md` zwingt alle Team-Agenten, strategische Widersprüche klar zu benennen statt dem Nutzer reflexartig zuzustimmen ([[10-Raw/18 Tips to Set Up Your Ultimate AI Second Brain for 2027 (Quelle).md#Tip #18|Q4]], <a href="https://www.youtube.com/watch?v=pXHpUyC54uQ&t=1697s" title="00:28:17">(V)</a>).

Julian Ivanov (2026) ergänzt ein **selbst-transformierendes Onboarding-Muster**: Eine heruntergeladene `CLAUDE.md` im Vault-Root fungiert anfangs als interaktives 15-bis-20-Minuten-Interview und schreibt sich nach Abschluss selbst zur dauerhaften Systemanweisung um — inklusive Nutzerkontext, Vault-Struktur sowie konkreter Sitzungs-Hooks (**Sitzungsstart:** Inbox prüfen und aufräumen anbieten; **bei Bedarf:** letzte 2–3 Daily Notes und aktive Projekte als Briefing lesen; **Sitzungsende:** Tageslog erstellen, Erkenntnisse im Projekt ablegen, Inbox leeren) ([[10-Raw/Obsidian + Claude Code So baust du dein zweites Gehirn (Quelle).md#CLAUDE.md Onboarding durchführen|Q5]], <a href="https://www.youtube.com/watch?v=NVUCQ-pzBn4&t=1285s" title="00:21:25">(V)</a>, <a href="https://www.youtube.com/watch?v=NVUCQ-pzBn4&t=1399s" title="00:23:19">(V)</a>). Regeln werden laufend im Chat statt durch manuelles Editieren gepflegt (*„Merk dir in deiner `CLAUDE.md`, dass…“*) ([[10-Raw/Obsidian + Claude Code So baust du dein zweites Gehirn (Quelle).md#5 Tipps aus der Praxis|Q5]], <a href="https://www.youtube.com/watch?v=NVUCQ-pzBn4&t=1959s" title="00:32:39">(V)</a>).

Patrick Tlauka (2026) verankert in seiner `CLAUDE.md` darüber hinaus die **[[Brain-First-Leiter und deterministische Indexierung vor KI-Nutzung|fünfstufige Brain-First-Leiter]]** (`INDEX.md` → `09 Wiki` → `qmd`-Suche ohne Dateiöffnung → genau eine Datei mit relevanter Sektion → Antwort), sodass Claude pro Wissensfrage nur noch wenige tausend Token statt ganzer Verzeichnisse einliest, und trennt die Struktur- sowie Ingest-Vorgaben des KI-gepflegten Wikis in eine eigene **`schema.md`** im Ordner `09 Wiki` ([[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Claude selbst und die Brain-First-Leiter|Q6]], [[10-Raw/Der echte Weg zum Second Brain Ohne Programmieren. Vergiss Obsidian (Quelle).md#Praxistest: Wiki-Ingest live mit versteckten Fehlern|Q6]], <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1338s" title="00:22:18">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1404s" title="00:23:24">(V)</a>, <a href="https://www.youtube.com/watch?v=mHSOsy_usAg&t=1619s" title="00:26:59">(V)</a>).
