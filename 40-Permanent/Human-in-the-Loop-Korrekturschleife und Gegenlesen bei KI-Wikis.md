---
type: permanent
tags:
  - informatik/ki/agenten
  - informatik/wissensmanagement
summary: Notwendigkeit menschlicher Qualitätskontrolle beim KI-Second-Brain durch Gegenlesen, direkte Feedback-Schleifen in Regeldateien, KI-geführte Interviews und MCP-Tool-Anbindung.
tier: core
Rel_AI: 3
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[CLAUDE.md als Verhaltensschicht für KI-Agenten]]"
    - "[[Die drei Grundoperationen eines LLM-Wikis (Ingest, Query, Lint)]]"
  related:
    - "[[Halluzinationsverfestigung in LLM-Wikis]]"
    - "[[6-Schritte-Aufbauplan für ein persönliches KI-Second-Brain]]"
created: 2026-12-05 08:46:00
updated: 2026-12-05 09:09:00
status: auto
---

# Human-in-the-Loop-Korrekturschleife und Gegenlesen bei KI-Wikis

Ein KI-gestütztes Second Brain ist kein Selbstläufer nach einmaligem Prompt-Import: Wer lediglich einen Start-Prompt einfügt und das System sich selbst überlässt, erzeugt innerhalb eines Monats wieder Datenchaos ([[10-Raw/SO baust du dir ein SECOND BRAIN 🧠 mit KI (6 Schritte) (Quelle).md|Q1]], <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=555s" title="00:09:15">(V)</a>). Da Sprachmodelle regelmäßig Fehlschlüsse ziehen, bildet eine aktive **Human-in-the-Loop-Korrekturschleife** den entscheidenden Qualitätshebel ([[10-Raw/SO baust du dir ein SECOND BRAIN 🧠 mit KI (6 Schritte) (Quelle).md|Q1]], <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=445s" title="00:07:25">(V)</a>):

- **Gegenlesen & doppelte Korrektur:** Der Nutzer liest die Schlüsse der KI beim [[Die drei Grundoperationen eines LLM-Wikis (Ingest, Query, Lint)|Ingest]] mit und gibt bei Fehlern direktes Feedback inklusive Begründung (*„Das ist falsch, weil… merk dir das“*). Die KI korrigiert daraufhin sowohl den konkreten Sachverhalt auf der Inhaltsseite als auch — falls ein strukturelles Muster zugrunde liegt — die Verhaltensregel in [[CLAUDE.md als Verhaltensschicht für KI-Agenten|`CLAUDE.md` / `AGENTS.md`]] ([[10-Raw/SO baust du dir ein SECOND BRAIN 🧠 mit KI (6 Schritte) (Quelle).md|Q1]], <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=454s" title="00:07:34">(V)</a>). Dasselbe Prinzip gilt für Stilpräferenzen (z. B. E-Mail-Regeln ohne Floskeln).
- **Aktives Interviewen & MCP-Integration:** Ergänzend zur passiven Dokumentenablage lässt sich die KI aktiv als Interviewer einsetzen, indem der Nutzer regelmäßig offene Fragen und Lücken abfragt und gemeinsam schließt; über das **Model Context Protocol (MCP)** können zudem externe Werkzeuge direkt angebunden werden, um aktuelle Zahlen und Daten automatisiert in das Wiki zu überführen ([[10-Raw/SO baust du dir ein SECOND BRAIN 🧠 mit KI (6 Schritte) (Quelle).md|Q1]], <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=373s" title="00:06:13">(V)</a>, <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=386s" title="00:06:26">(V)</a>). Dadurch wächst das Second Brain analog zu einem lebendigen Organismus mit den eigenen Korrekturen und Entscheidungen mit ([[10-Raw/SO baust du dir ein SECOND BRAIN 🧠 mit KI (6 Schritte) (Quelle).md|Q1]], <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=571s" title="00:09:31">(V)</a>).
- **Staging-Protokoll für Regeländerungen (`agents updated`) & Session Trust Tokens:** Paul O'Malley verankert den *Human-in-the-Loop* technisch über eine zweistufige Freigabeschleife: Wenn der Agent neue Systemregeln oder eigene Werkzeuge (über [[Session History und Create Command als KI-Erweiterungsschleife|`Create Command`]]) entwirft, schreibt er diese nicht direkt in die aktive `AGENTS`-Datei, sondern erzeugt eine Staging-Datei (`agents updated`), die der Nutzer prüft und manuell übernimmt (*„Junior-Mitarbeiter entwirft den Vertrag, der Boss unterschreibt“*). Für Dateioperationen balancieren temporäre *Session Trust Tokens* („Don't ask again for this session“) Sicherheit und Komfort ([[10-Raw/I Built a Second Brain That Organises Itself (and you can too!) (Quelle).md#The Setup Wizard: Teaching AI to drive|Q2]], <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=1022s" title="00:17:02">(V)</a>, <a href="https://www.youtube.com/watch?v=g8hmAjogElQ&t=1052s" title="00:17:32">(V)</a>).
- **Laufende Stil- und Entscheidungskorrekturen als Wachstumsmotor:** Julian Ivanov zeigt das Prinzip im Alltag anhand von Schreibstil-Korrekturen: Bemerkt man bei einem LinkedIn-Entwurf störende Gedankenstriche, genügt die Anweisung *„Nutze keine Gedankenstriche, merke dir das bei meinem Schreibstil“* — Claude ergänzt dies selbstständig unter *No-Gos* (weder als Satz- noch als Aufzählungszeichen) und überarbeitet den Text sofort. Generell gilt die Regel, bei jeder neu entdeckten Referenz, Regel oder Entscheidung explizit zu sagen *„Merk dir das“*, weil genau dadurch der [[Der Compound-Effekt im KI-Wissensmanagement|Compound-Effekt]] angetrieben wird ([[10-Raw/Obsidian + Claude Code So baust du dein zweites Gehirn (Quelle).md#5 Vorteile eines zweiten Gehirns|Q3]], [[10-Raw/Obsidian + Claude Code So baust du dein zweites Gehirn (Quelle).md#5 Tipps aus der Praxis|Q3]], <a href="https://www.youtube.com/watch?v=NVUCQ-pzBn4&t=311s" title="00:05:11">(V)</a>, <a href="https://www.youtube.com/watch?v=NVUCQ-pzBn4&t=1892s" title="00:31:32">(V)</a>).
