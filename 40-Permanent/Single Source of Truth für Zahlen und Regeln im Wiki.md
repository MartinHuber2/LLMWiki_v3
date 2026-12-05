---
type: permanent
tags:
  - informatik/wissensmanagement
  - informatik/softwarearchitektur
  - meta/zettelkasten
summary: Normierungsprinzip für LLM-Wikis, wonach Zahlen immer mit Datum und Quelle versehen werden und jede Zahl oder Regel exakt an einer kanonischen Stelle steht, auf die andere Seiten nur verlinken.
tier: core
Rel_AI: 2
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[Die drei Grundoperationen eines LLM-Wikis (Ingest, Query, Lint)]]"
  related:
    - "[[Halluzinationsverfestigung in LLM-Wikis]]"
    - "[[Human-in-the-Loop-Korrekturschleife und Gegenlesen bei KI-Wikis]]"
    - "[[Referenz-Trennung zwischen Skills und Second-Brain-Kontext]]"
created: 2026-12-05 08:46:00
updated: 2026-12-05 09:04:00
status: auto
---

# Single Source of Truth für Zahlen und Regeln im Wiki

Beim Aufbau eines KI-gepflegten Wikis entstehen leicht stille Inkonsistenzen, sobald veränderliche Werte oder Steuerungsregeln redundant in mehreren Notizen kopiert werden ([[10-Raw/SO baust du dir ein SECOND BRAIN 🧠 mit KI (6 Schritte) (Quelle).md|Q1]], <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=484s" title="00:08:04">(V)</a>). Aus der Praxis leiten BASIC thinking zwei strikte Prinzipien ab, die dem informatischen Prinzip der *Single Source of Truth* entsprechen^[inferred]:

1. **Temporalität und Provenienz von Kennzahlen:** Zahlenwerte dürfen niemals statisch ohne Kontext in eine Wiki-Seite eingetragen werden, sondern **immer mit Datum und Quellenangabe**. Andernfalls bleibt ein veralteter Wert Monate später unbemerkt als vermeintlicher Fakt bestehen ([[10-Raw/SO baust du dir ein SECOND BRAIN 🧠 mit KI (6 Schritte) (Quelle).md|Q1]], <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=484s" title="00:08:04">(V)</a>).
2. **Zentralisierung statt Duplizierung:** Jede Kennzahl und jede Verhaltensregel steht an **genau einer einzigen Stelle**. Alle anderen Seiten (z. B. Arbeitsabläufe, die auf Projektziele Bezug nehmen) kopieren die Werte nicht, sondern verlinken ausschließlich auf diese kanonische Quellseite ([[10-Raw/SO baust du dir ein SECOND BRAIN 🧠 mit KI (6 Schritte) (Quelle).md|Q1]], <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=200s" title="00:03:20">(V)</a>, <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=496s" title="00:08:16">(V)</a>). Fehlt diese Disziplin, verteilen sich etwa Projektziele rasch auf sieben verschiedene Dateien mit teils widersprüchlichem Stand, was die Fehlergefahr bei späteren [[Die drei Grundoperationen eines LLM-Wikis (Ingest, Query, Lint)|Abfragen (Query)]] und [[Halluzinationsverfestigung in LLM-Wikis|Halluzinationsverstärkung]] massiv erhöht ([[10-Raw/SO baust du dir ein SECOND BRAIN 🧠 mit KI (6 Schritte) (Quelle).md|Q1]], <a href="https://www.youtube.com/watch?v=GHEkroDe1-U&t=496s" title="00:08:16">(V)</a>). Ben AI (Tip #12) überträgt exakt dieses Prinzip auf **Agenten-Skills**: Statt Kopien von Strategie-, Brand-Voice- oder Pricing-Dokumenten in zehn einzelne Skills einzubetten (die dann veralten), verweisen alle Skills über [[Referenz-Trennung zwischen Skills und Second-Brain-Kontext|Zentralreferenzen auf das Second Brain]] — eine Änderung aktualisiert sofort sämtliche Skills ([[10-Raw/18 Tips to Set Up Your Ultimate AI Second Brain for 2027 (Quelle).md#Tip #12|Q2]], <a href="https://www.youtube.com/watch?v=pXHpUyC54uQ&t=1150s" title="00:19:10">(V)</a>).
