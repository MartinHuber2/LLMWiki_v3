---
type: permanent
tags:
  - informatik/ki
  - informatik/wissensmanagement
  - meta/zettelkasten
summary: Karpathys drei operative Kernfunktionen Ingest (sequentielles Einlesen), Query (Abfrage mit Rückspeicherung neuer Synthesen) und Lint (periodische Konsistenzprüfung).
tier: core
Rel_AI: 1
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[LLM-Wiki (Karpathy-Architektur)]]"
    - "[[CLAUDE.md als Verhaltensschicht für KI-Agenten]]"
  related:
    - "[[Human-in-the-Loop-Korrekturschleife und Gegenlesen bei KI-Wikis]]"
    - "[[Single Source of Truth für Zahlen und Regeln im Wiki]]"
    - "[[6-Schritte-Aufbauplan für ein persönliches KI-Second-Brain]]"
    - "[[Second-Brain-Optimizer und Health-Score-Wartung]]"
created: 2026-12-05 08:46:00
updated: 2026-12-05 09:04:00
status: auto
---

# Die drei Grundoperationen eines LLM-Wikis (Ingest, Query, Lint)

Im Betriebsmodell von [[LLM-Wiki (Karpathy-Architektur)|Karpathys LLM-Wiki]] werden Aufbau und laufende Pflege durch drei fest definierte Grundoperationen gesteuert, die in der Regeldatei [[CLAUDE.md als Verhaltensschicht für KI-Agenten|`CLAUDE.md` / `AGENTS.md`]] verankert sind ([[10-Raw/SO baust du dir ein SECOND BRAIN 🧠 mit KI (6 Schritte) (Quelle).md|Q1]], <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=237s" title="00:03:57">(V)</a>):

1. **Ingest (Aufnehmen neuer Quellen):** Basierend auf der Regel *„Echtes Material schlägt Erzählen“* werden Primärdokumente (Leitfäden, Präsentationen, Linklisten, Zahlenauswertungen) in `raw/` archiviert und in das Wiki überführt. Laut Karpathy berührt bereits eine einzige Quelle schnell **10 bis 15 Wiki-Seiten**; anschließend werden Inhaltsverzeichnis (`index.md`) und Protokoll (`log.md`) aktualisiert. Empfohlen wird ausdrücklich ein **sequentielles Einlesen** (eine Quelle nach der anderen statt 20 auf einmal), um Fehlinterpretationen sofort abfangen zu können ([[10-Raw/SO baust du dir ein SECOND BRAIN 🧠 mit KI (6 Schritte) (Quelle).md|Q1]], <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=311s" title="00:05:11">(V)</a>, <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=341s" title="00:05:41">(V)</a>).
2. **Query (Abfragen & Rückspeichern):** Bei einer Frage orientiert sich der Agent am Inhaltsverzeichnis und liest gezielt relevante Seiten. Entscheidender Mechanismus ist der **Synthese-Kreislauf**: Gute Analysen oder Vergleiche dürfen nicht im Chatverlauf verschwinden, sondern werden per Anweisung (*„leg das als Seite ab“*) ins Wiki zurückgeschrieben, sodass Analysen wiederum zukünftiges Wissen stärken ([[10-Raw/SO baust du dir ein SECOND BRAIN 🧠 mit KI (6 Schritte) (Quelle).md|Q1]], <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=383s" title="00:06:23">(V)</a>, <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=423s" title="00:07:03">(V)</a>).
3. **Lint (Aufräumen & Konsistenzprüfung):** Angelehnt an die Softwareentwicklung prüft der Agent das Wiki gezielt auf Widersprüche, veraltete Aussagen, unverknüpfte Seiten, fehlende Querverweise sowie Wissenslücken für künftige Quellen. Damit das System nach einigen Wochen nicht verwahrlost, wird der Lint-Lauf idealerweise über eine **geplante Aufgabe** automatisiert (z. B. wöchentlich montags um 07:00 Uhr) ([[10-Raw/SO baust du dir ein SECOND BRAIN 🧠 mit KI (6 Schritte) (Quelle).md|Q1]], <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=496s" title="00:08:16">(V)</a>, <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=527s" title="00:08:47">(V)</a>).

Ben AI (Tip #9 & #10) konkretisiert diesen Betriebstakt in zwei automatisierte Skills: Einen täglichen **Second Brain Operator** (zieht geplante Updates aus Meeting-Transkripten, CRM, E-Mail, Slack, aktualisiert oder löscht veraltete Notizen sofort, speichert aber nur Erkenntnisse) sowie einen wöchentlichen/zweiwöchentlichen [[Second-Brain-Optimizer und Health-Score-Wartung|**Second Brain Optimizer**]] (prüft Map/Index, hält `AGENTS.md` <200 Zeilen, repariert Links/Duplikate und vergibt einen *Health Score*) ([[10-Raw/18 Tips to Set Up Your Ultimate AI Second Brain for 2027 (Quelle).md#Tip #9|Q2]], [[10-Raw/18 Tips to Set Up Your Ultimate AI Second Brain for 2027 (Quelle).md#Tip #10|Q2]], <a href="https://www.youtube.com/watch?v=pXHpUyC54uQ&t=830s" title="00:13:50">(V)</a>, <a href="https://www.youtube.com/watch?v=pXHpUyC54uQ&t=913s" title="00:15:13">(V)</a>).
