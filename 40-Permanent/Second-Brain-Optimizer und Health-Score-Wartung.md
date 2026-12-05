---
type: permanent
tags:
  - informatik/wissensmanagement
  - informatik/ki/agenten
summary: Periodischer Health-Check für wachsende Second Brains (Map/Index-Abgleich, Broken-Link- & Widerspruchs-Bereinigung, Token-Diät und 0–100 Health Score) nach Anthropic- und Karpathy-Mustern.
tier: core
Rel_AI: 5
Rel_User:
provenance:
  extracted: 0.95
  inferred: 0.05
  ambiguous: 0.0
links:
  uses:
    - "[[Die drei Grundoperationen eines LLM-Wikis (Ingest, Query, Lint)]]"
    - "[[CLAUDE.md als Verhaltensschicht für KI-Agenten]]"
  related:
    - "[[Skalierungsgrenzen und Multi-Vault-Strategie bei LLM-Wikis]]"
created: 2026-12-05 09:04:00
updated: 2026-12-05 09:04:00
status: auto
---

# Second-Brain-Optimizer und Health-Score-Wartung

Sobald ein Second Brain über tägliche Updates auf hunderte oder tausende Dateien anwächst, driften Ordnerstruktur und Index auseinander, während gleichzeitig Duplikate, Widersprüche und isolierte Notizen zunehmen ([[10-Raw/18 Tips to Set Up Your Ultimate AI Second Brain for 2027 (Quelle).md#Tip #10|Q1]], <a href="https://www.youtube.com/watch?v=pXHpUyC54uQ&t=913s" title="00:15:13">(V)</a>). Ben AI (Tip #10) bündelt die Wartungsprinzipien von Anthropic und Andrej Karpathy in einem periodischen (wöchentlich oder zweiwöchentlich automatisiert laufenden) **Optimizer-Check** über drei Säulen ([[10-Raw/18 Tips to Set Up Your Ultimate AI Second Brain for 2027 (Quelle).md#Tip #10|Q1]], <a href="https://www.youtube.com/watch?v=pXHpUyC54uQ&t=942s" title="00:15:42">(V)</a>):

1. **Map- & Index-Synchronisierung:** Prüft, ob jeder Ordner in der zentralen `AGENTS.md` steht, ob große Unterordner eigene Index-Dateien besitzen, ob das Routing stimmt und ob `AGENTS.md` unter **200 Zeilen** bleibt ([[10-Raw/18 Tips to Set Up Your Ultimate AI Second Brain for 2027 (Quelle).md#Tip #10|Q1]], <a href="https://www.youtube.com/watch?v=pXHpUyC54uQ&t=942s" title="00:15:42">(V)</a>).
2. **Notiz- & Graph-Hygiene (Karpathy-Lint):** Behebt Broken Links, räumt Duplikate sowie verwaiste Seiten ohne eingehende Verweise auf und identifiziert widersprüchliche Aussagen ([[Die drei Grundoperationen eines LLM-Wikis (Ingest, Query, Lint)]]) ([[10-Raw/18 Tips to Set Up Your Ultimate AI Second Brain for 2027 (Quelle).md#Tip #10|Q1]], <a href="https://www.youtube.com/watch?v=pXHpUyC54uQ&t=974s" title="00:16:14">(V)</a>).
3. **Token-Diät & Health Score:** Kürzt überlange Dateien, entfernt unnötige Token-Treiber, bereinigt unklare Dateinamen sowie fehlende Labels und gibt am Ende einen **Health Score (0–100)** samt Bericht aus — kleinere Fixes werden direkt ausgeführt, größere Änderungen vorab vom Nutzer freigegeben ([[10-Raw/18 Tips to Set Up Your Ultimate AI Second Brain for 2027 (Quelle).md#Tip #10|Q1]], <a href="https://www.youtube.com/watch?v=pXHpUyC54uQ&t=985s" title="00:16:25">(V)</a>, <a href="https://www.youtube.com/watch?v=pXHpUyC54uQ&t=1004s" title="00:16:44">(V)</a>).
